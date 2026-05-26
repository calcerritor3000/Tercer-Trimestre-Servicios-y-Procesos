async function entrenar(ev) {
  ev.preventDefault();
  const msg = document.getElementById("trainMsg");
  const file = document.getElementById("fileInput").files[0];
  if (!file) {
    msg.textContent = "Selecciona un archivo .txt";
    msg.className = "error";
    return;
  }
  msg.textContent = "Entrenando...";
  msg.className = "";
  const fd = new FormData();
  fd.append("file", file);
  try {
    const res = await fetch("/ingest", { method: "POST", body: fd });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "Error");
    msg.textContent = `OK: ${data.chunks} chunks guardados en ChromaDB`;
    msg.className = "ok";
  } catch (e) {
    msg.textContent = e.message;
    msg.className = "error";
  }
}

async function preguntar(ev) {
  ev.preventDefault();
  const err = document.getElementById("askError");
  const iaBox = document.getElementById("iaBox");
  const ragBox = document.getElementById("ragBox");
  const human = document.getElementById("humanAnswer");
  const chunksList = document.getElementById("chunksList");
  const modelEl = document.getElementById("modelName");
  const q = document.getElementById("questionInput").value.trim();

  err.textContent = "";
  iaBox.style.display = "none";
  ragBox.style.display = "none";

  if (!q) {
    err.textContent = "Escribe una pregunta";
    return;
  }

  err.textContent = "La IA esta pensando (Ollama)...";
  try {
    const res = await fetch("/ask", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question: q }),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "Error");

    err.textContent = "";
    human.textContent = data.human_answer || "(sin respuesta)";
    modelEl.textContent = "Modelo IA: " + (data.model || "Ollama");
    chunksList.innerHTML = "";
    (data.raw_chunks || []).forEach((c) => {
      const li = document.createElement("li");
      li.textContent = c;
      chunksList.appendChild(li);
    });
    iaBox.style.display = "block";
    ragBox.style.display = "block";
  } catch (e) {
    err.textContent = e.message;
    err.className = "error";
  }
}

document.getElementById("trainForm").addEventListener("submit", entrenar);
document.getElementById("askForm").addEventListener("submit", preguntar);
