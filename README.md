# AI Study Agent

AI Study Agent is a full-stack AI-powered productivity platform designed to help students study more efficiently through intelligent tutoring, PDF summarization, quiz generation, and study planning.

This project was built as a rapid prototype within 3 days, with a focus on practical functionality, modular backend architecture, and real problem-solving under time constraints.

---

# Features

## AI Study Chat
- Ask academic or conceptual questions
- Get AI-generated explanations
- Persistent chat history using SQLite

## PDF Summarizer
- Upload study notes or academic PDFs
- Extracts readable text
- Generates concise AI summaries

## Quiz Generator
- Generate quizzes by:
  - Topic
  - Difficulty
  - Number of questions
- Useful for mock tests and revision

## Study Planner
- Creates personalized study plans based on:
  - Subject
  - Exam date
  - Daily study hours

---

# Tech Stack

## Frontend
- Streamlit

## Backend
- FastAPI
- Python

## Database
- SQLite

## AI Model
- Ollama (Local LLM)
- Qwen 2.5 Coder

## Document Processing
- PyPDF / PDF text extraction

---

# Why Local LLM (Ollama)?
Initially, cloud LLM APIs were tested, but quota limitations, dependency conflicts, and API reliability issues created bottlenecks.  
To improve control, privacy, and development speed, the system was migrated to a local-first architecture using Ollama.

### Benefits:
- No API quota dependency
- Faster development iteration
- Offline capability
- More control over model usage

---

# Project Architecture

```bash
ai_sudy_agent/
│
├── app.py                  # Streamlit Frontend
│
└── backend/
    ├── main.py             # FastAPI Entry Point
    ├── chains.py           # AI / Ollama Logic
    ├── database.py         # SQLite Database Logic
    ├── schemas.py          # Request Schemas
    ├── study_agent.db      # SQLite DB
    │
    └── routers/
        ├── chat.py
        ├── document.py
        ├── quiz.py
        └── planner.py
