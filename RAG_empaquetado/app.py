from flask import Flask, render_template, request

from rag_service import RAGService

app = Flask(__name__)
_rag: RAGService | None = None


def get_rag() -> RAGService:
    global _rag
    if _rag is None:
        _rag = RAGService()
    return _rag


@app.get("/health")
def health() -> dict:
    return {"ok": True}


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/train")
def train():
    upload = request.files.get("file")
    if upload is None or upload.filename == "":
        return render_template("index.html", train_error="Selecciona un archivo .txt")

    text = upload.read().decode("utf-8", errors="ignore")
    if not text.strip():
        return render_template("index.html", train_error="El archivo esta vacio")

    try:
        chunks = get_rag().ingest_text(text, source_name=upload.filename)
    except Exception as exc:
        return render_template("index.html", train_error=str(exc))

    return render_template(
        "index.html",
        train_ok="¡Listo! Tu asistente ya conoce el documento.",
        chunks_count=chunks,
        source_name=upload.filename,
    )


@app.post("/ask")
def ask():
    question = request.form.get("question", "").strip()
    if not question:
        return render_template("index.html", ask_error="Escribe una pregunta")

    try:
        result = get_rag().answer(question)
    except Exception as exc:
        return render_template("index.html", ask_error=str(exc), question=question)

    return render_template(
        "index.html",
        question=question,
        raw_chunks=result["context"],
        answer=result["answer"],
        model=result["model"],
        trained_hint=True,
    )


if __name__ == "__main__":
    import os

    port = int(os.environ.get("FLASK_PORT", "5000"))
    # use_reloader=False evita cierres raros en Windows
    app.run(host="127.0.0.1", port=port, debug=False, use_reloader=False)
