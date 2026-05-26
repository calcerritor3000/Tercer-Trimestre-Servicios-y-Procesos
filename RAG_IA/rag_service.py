import os
import subprocess
import uuid
from dataclasses import dataclass
from typing import List

import certifi
import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

os.environ.setdefault("SSL_CERT_FILE", certifi.where())
os.environ.setdefault("REQUESTS_CA_BUNDLE", certifi.where())


@dataclass
class RAGConfig:
    collection_name: str = "docs_ia"
    embedding_model: str = "all-MiniLM-L6-v2"
    ollama_model: str = "llama3.1:8b"
    chunk_size: int = 700
    overlap: int = 120
    top_k: int = 4


class RAGService:
    def __init__(self, config: RAGConfig | None = None) -> None:
        self.config = config or RAGConfig()
        self.client = chromadb.PersistentClient(path="./chroma_db")
        self._collection = None
        self._embedding_fn = None

    @property
    def embedding_fn(self):
        if self._embedding_fn is None:
            self._embedding_fn = SentenceTransformerEmbeddingFunction(
                model_name=self.config.embedding_model
            )
        return self._embedding_fn

    @property
    def collection(self):
        if self._collection is None:
            self._collection = self.client.get_or_create_collection(
                name=self.config.collection_name,
                embedding_function=self.embedding_fn,
            )
        return self._collection

    def _chunk_text(self, text: str) -> List[str]:
        clean = " ".join(text.split())
        chunks = []
        i = 0
        while i < len(clean):
            chunk = clean[i : i + self.config.chunk_size]
            if chunk.strip():
                chunks.append(chunk)
            i += self.config.chunk_size - self.config.overlap
        return chunks

    def ingest_text(self, text: str, source_name: str) -> int:
        chunks = self._chunk_text(text)
        ids = [str(uuid.uuid4()) for _ in chunks]
        metadatas = [{"source": source_name, "idx": i} for i, _ in enumerate(chunks)]
        self.collection.add(ids=ids, documents=chunks, metadatas=metadatas)
        return len(chunks)

    def retrieve(self, question: str) -> List[str]:
        results = self.collection.query(query_texts=[question], n_results=self.config.top_k)
        return results.get("documents", [[]])[0]

    def _build_prompt(self, question: str, context_docs: List[str]) -> str:
        context = "\n\n".join([f"- {doc}" for doc in context_docs]) or "- Sin contexto"
        return (
            "Eres un asistente tecnico. Responde en espanol de forma precisa.\n"
            "Usa el contexto recuperado. Si no alcanza, dilo explicitamente.\n\n"
            f"Contexto:\n{context}\n\n"
            f"Pregunta: {question}\n"
            "Respuesta:"
        )

    def _run_ollama(self, prompt: str) -> str:
        try:
            completed = subprocess.run(
                ["ollama", "run", self.config.ollama_model, prompt],
                check=True,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=120,
            )
            out = (completed.stdout or "").strip()
            if not out:
                raise RuntimeError("Ollama no devolvio texto. Ejecuta: ollama pull llama3.1:8b")
            return out
        except FileNotFoundError as exc:
            raise RuntimeError(
                "Ollama no esta instalado. Instalalo desde https://ollama.com y ejecuta: ollama pull llama3.1:8b"
            ) from exc
        except subprocess.CalledProcessError as exc:
            err = (exc.stderr or exc.stdout or "Error en Ollama").strip()
            raise RuntimeError(err) from exc
        except subprocess.TimeoutExpired as exc:
            raise RuntimeError("Ollama tardo demasiado en responder.") from exc

    def answer(self, question: str) -> dict:
        context_docs = self.retrieve(question)
        prompt = self._build_prompt(question, context_docs)
        response = self._run_ollama(prompt)
        return {
            "question": question,
            "answer": response,
            "context": context_docs,
            "model": self.config.ollama_model,
        }
