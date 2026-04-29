from sqlalchemy import Column, Integer, String, DateTime
from backend.database import Base
import datetime

class ChatHistory(Base):
    __tablename__ = "chat_history"

    id = Column(Integer, primary_key=True, index=True)
    user_message = Column(String, index=True)
    ai_response = Column(String)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

class StudyPlan(Base):
    __tablename__ = "study_plans"

    id = Column(Integer, primary_key=True, index=True)
    subject = Column(String, index=True)
    exam_date = Column(String)
    hours_per_day = Column(Integer)