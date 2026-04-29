import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME = os.path.join(BASE_DIR, "study_agent.db")


def init_db():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT,
            content TEXT
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS uploaded_files (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT,
            summary TEXT
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS quizzes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic TEXT,
            quiz_content TEXT
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS study_plans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject TEXT,
            plan_content TEXT
        )
        """)

        conn.commit()


def add_chat_message(role, content):
    with sqlite3.connect(DB_NAME) as conn:
        conn.cursor().execute(
            "INSERT INTO chat_history (role, content) VALUES (?, ?)",
            (role, content)
        )
        conn.commit()


def get_chat_history():
    with sqlite3.connect(DB_NAME) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.cursor().execute(
            "SELECT * FROM chat_history"
        ).fetchall()

        return [dict(row) for row in rows]


def add_uploaded_file(filename, summary):
    with sqlite3.connect(DB_NAME) as conn:
        conn.cursor().execute(
            "INSERT INTO uploaded_files (filename, summary) VALUES (?, ?)",
            (filename, summary)
        )
        conn.commit()


def add_quiz(topic, quiz_content):
    with sqlite3.connect(DB_NAME) as conn:
        conn.cursor().execute(
            "INSERT INTO quizzes (topic, quiz_content) VALUES (?, ?)",
            (topic, quiz_content)
        )
        conn.commit()


def add_study_plan(subject, plan_content):
    with sqlite3.connect(DB_NAME) as conn:
        conn.cursor().execute(
            "INSERT INTO study_plans (subject, plan_content) VALUES (?, ?)",
            (subject, plan_content)
        )
        conn.commit()