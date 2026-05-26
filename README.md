# Tercer Trimestre — Servicios y Procesos

Proyectos de la asignatura: RAG, RAG + IA, RAG empaquetado (Flask) y CSS3D.

## Estructura

| Carpeta | Descripción | Puerto |
|---------|-------------|--------|
| `RAG/` | RAG base: embeddings + ChromaDB + chunks (sin IA) | 8001 |
| `RAG_IA/` | RAG + IA con Ollama (FastAPI) | 8000 |
| `RAG_empaquetado/` | DocuChat — Flask para usuario final | 5000 |
| `CSS3D/` | Demo 3D del pipeline RAG + IA | 5500 |

## Requisitos

- Python 3.11+
- [Ollama](https://ollama.com) (solo RAG_IA y RAG_empaquetado): `ollama pull llama3.1:8b`

## Arranque rápido

```powershell
cd RAG
.\run.ps1

cd ..\RAG_IA
.\run.ps1

cd ..\RAG_empaquetado
.\run.ps1

cd ..\CSS3D
.\run.ps1
```

Panel de enlaces: abrir `index.html` en la raíz.

## Autor

Jorge Calcerrada — [GitHub](https://github.com/calcerritor3000)
