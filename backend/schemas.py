from pydantic import BaseModel

class ChatRequest(BaseModel):
    prompt: str

class QuizRequest(BaseModel):
    topic: str
    difficulty: str
    num_questions: int

class PlannerRequest(BaseModel):
    subject: str
    exam_date: str
    hours_per_day: int