from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import database
from routers import chat, document, quiz, planner

# Initialize SQLite tables
database.init_db()

app = FastAPI(title="AI Study Agent API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat.router)
app.include_router(document.router)
app.include_router(quiz.router)
app.include_router(planner.router)