+-PDF RAG Chatbot (Python + ChromaDB + Ollama)

This project is use to short list user resume as per job description

## Architecture

`PDF → PyPDF → Text chunks → all-MiniLM-L6-v2 embeddings → ChromaDB`

**Question answering (each query)**

`Question → all-MiniLM-L6-v2 embedding → ChromaDB top-k search → Prompt builder → Ollama / qwen-local → Answer`

qwen-local model is use to answer all your query regarding this resume.
## Technology stack

- Python 3.12 (development environment)
- `pypdf` for PDF extraction
- `sentence-transformers` with `all-MiniLM-L6-v2` for 384-dimensional embeddings
- `numpy` for numerical arrays / manual cosine similarity experiments
- `chromadb` for persistent vector search (cosine distance)
- `ollama` Python SDK and a locally imported `qwen-local:latest` model for answer generation

## Project structure

## Prerequisites

1. Python 3.12-0 available in PowerShell.
2. Ollama installed and running locally at `http://localhost:11434`.
3. A local Ollama model registered as `qwen-local:latest` (or change the model name in `src/llm.py`).
4. A PDF you have permission to process. Avoid committing personal or confidential documents.

## Setup (Windows PowerShell)


just run requiremtn.txt and start with main.py and your resume in documents folder

## Local LLM
The prototype was tested with a **Qwen2.5 0.5B Instruct Q2_K** GGUF model imported into Ollama as `qwen-local`. The model is small and may produce inaccurate or irrelevant answers.

