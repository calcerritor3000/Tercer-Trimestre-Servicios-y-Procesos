# Que subir a GitHub

Puedes usar **un solo repositorio** con las 4 carpetas, o **4 repositorios** (uno por ejercicio). Lo importante es no subir datos generados ni entornos virtuales.

## NO subir nunca

| Carpeta/archivo | Por que |
|----------------|---------|
| `chroma_db/` | Base de datos local, se crea al entrenar |
| `.venv/` / `venv/` | Entorno virtual de Python |
| `__pycache__/` | Cache de Python |
| `.env` | Claves secretas (si las tuvieras) |
| `.cache/` | Modelos descargados de HuggingFace |

El archivo `.gitignore` de la raiz ya los excluye.

## Archivos de la RAIZ (opcional)

| Subir | No subir (basura antigua) |
|-------|---------------------------|
| `index.html` | `app.py` |
| `INICIO.html` | `rag_service.py` |
| `README.md` | `requirements.txt` (el de raiz) |
| `.gitignore` | `run.ps1` (el de raiz) |
| `GITHUB.md` | |
| `ABRIR_ENLACES.ps1` | |

---

## 1) RAG (carpeta `RAG/`)

**Que subir:**
```
RAG/
  app.py
  rag_core.py
  requirements.txt
  run.ps1
  static/
    index.html
    styles.css
    app.js
```

**Que hace:** embeddings + ChromaDB + busqueda de chunks (sin IA).

---

## 2) RAG + IA (carpeta `RAG_IA/`)

**Que subir:**
```
RAG_IA/
  app.py
  rag_service.py
  requirements.txt
  run.ps1
  static/
    index.html
    styles.css
    app.js
```

**Que hace:** RAG + respuesta humana con Ollama (FastAPI).

---

## 3) RAG empaquetado (carpeta `RAG_empaquetado/`)

**Que subir:**
```
RAG_empaquetado/
  app.py
  rag_service.py
  requirements.txt
  run.ps1
  templates/
    index.html
  static/
    styles.css
    app.js
  Dockerfile
  docker-compose.yml
```

**Que hace:** misma logica con interfaz Flask (DocuChat).

---

## 4) CSS3D (carpeta `CSS3D/`)

**Que subir:**
```
CSS3D/
  index.html
  styles.css
  script.js
  run.ps1
```

**Que hace:** demo 3D del pipeline RAG+IA (solo HTML/CSS/JS).

---

## Un repositorio vs cuatro

### Opcion A — Un repo (recomendado para clase)
```
Servicios-y-procesos/
  .gitignore
  README.md
  index.html
  RAG/
  RAG_IA/
  RAG_empaquetado/
  CSS3D/
```

### Opcion B — Cuatro repos
- `rag-base`
- `rag-ia`
- `rag-empaquetado`
- `css3d-rag`

Cada uno solo con los archivos de su carpeta.

---

## Comandos Git (un solo repo)

```powershell
cd "C:\Users\PC\Desktop\Servicios y procesos"
git init
git add .gitignore README.md GITHUB.md index.html INICIO.html
git add RAG/ RAG_IA/ RAG_empaquetado/ CSS3D/
git status
git commit -m "Proyectos RAG, RAG+IA, empaquetado y CSS3D"
git remote add origin https://github.com/TU_USUARIO/TU_REPO.git
git push -u origin main
```

Revisa `git status` antes del commit: no debe aparecer `chroma_db`, `.venv` ni `__pycache__`.

---

## README en GitHub (texto sugerido)

Incluye en cada proyecto o en el README general:

1. Que hace el ejercicio (1 linea).
2. Como instalar: `pip install -r requirements.txt`
3. Como ejecutar: `.\run.ps1` o comando uvicorn/flask.
4. URL local (8001, 8000, 5000, 5500).
5. Para IA: necesitas Ollama + `ollama pull llama3.1:8b`.
