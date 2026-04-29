# AI Study Agent

AI Study Agent is a lightweight study helper with a Streamlit UI and a FastAPI backend. It uses a local Ollama model to answer study questions, summarize PDFs, generate quizzes, and create study plans, while storing history in a SQLite database.

## Features
- 💬 Chat-based study Q&A
- 📄 PDF summarization (first 3 pages)
- 🧠 Quiz generation by topic and difficulty
- 📅 Study plan creation based on exam date

## Architecture
- `app.py`: Streamlit frontend
- `backend/main.py`: FastAPI application
- `backend/routers/`: API endpoints for chat, document, quiz, and planner
- `backend/database.py`: SQLite persistence (`backend/study_agent.db`)
- `backend/chains.py`: Ollama prompts and model calls

## Prerequisites
- Python 3.9+
- Ollama running locally with the model `qwen2.5-coder:latest`

```bash
ollama pull qwen2.5-coder
ollama serve
```

## Setup
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the backend (FastAPI)
```bash
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8001
```

## Run the frontend (Streamlit)
```bash
streamlit run app.py
```

Open the app at http://localhost:8501.

## Configuration
- The frontend calls the backend at `http://localhost:8001` (see `API_URL` in `app.py`).
- The Ollama endpoint is `http://localhost:11434` (see `backend/chains.py`).

## Notes
- If you see backend connection errors in the UI, confirm the FastAPI server is running.
- PDF summarization only extracts text from the first three pages.
