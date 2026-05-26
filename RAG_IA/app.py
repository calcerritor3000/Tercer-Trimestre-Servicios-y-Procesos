from pathlib import Path

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from rag_service import RAGConfig, RAGService

app = FastAPI(title="RAG + IA (Ollama)")
_rag: RAGService | None = None

STATIC = Path(__file__).parent / "static"


def get_rag() -> RAGService:
    global _rag
    if _rag is None:
        _rag = RAGService()
    return _rag


app.mount("/static", StaticFiles(directory=STATIC), name="static")


@app.get("/")
def home():
    return FileResponse(STATIC / "index.html")


@app.get("/health")
def health() -> dict:
    return {"ok": True, "ia": "ollama", "modelo": RAGConfig().ollama_model}


@app.post("/ingest")
async def ingest_file(file: UploadFile = File(...)) -> dict:
    raw = await file.read()
    text = raw.decode("utf-8", errors="ignore")
    if not text.strip():
        raise HTTPException(status_code=400, detail="El archivo esta vacio")
    try:
        chunks = get_rag().ingest_text(text, source_name=file.filename or "archivo")
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    return {"ok": True, "chunks": chunks}


@app.post("/ask")
def ask(payload: dict) -> dict:
    question = payload.get("question", "").strip()
    if not question:
        raise HTTPException(status_code=400, detail="Falta 'question'")
    try:
        result = get_rag().answer(question)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    return {
        "question": question,
        "raw_chunks": result["context"],
        "human_answer": result["answer"],
        "model": result["model"],
    }
