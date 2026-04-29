import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5-coder:latest"  # Check exact name with: ollama list


def ask_ollama(prompt: str) -> str:
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )

    response.raise_for_status()

    data = response.json()

    return data.get("response", "No response from Ollama.")


def answer_study_question(question: str) -> str:
    prompt = f"""
You are a helpful AI study tutor.
Answer clearly, accurately, and simply.

Question:
{question}
"""
    return ask_ollama(prompt)


def summarize_document(text: str) -> str:
    prompt = f"""
Summarize the following study material into 3 concise bullet points:

{text}
"""
    return ask_ollama(prompt)


def generate_quiz(topic: str, difficulty: str, num_questions: int) -> str:
    prompt = f"""
Create a {difficulty} {num_questions}-question multiple choice quiz on {topic}.
Each question should have 4 options.
Provide answers at the end.
"""
    return ask_ollama(prompt)


def create_study_plan(subject: str, exam_date: str, hours: int) -> str:
    prompt = f"""
Create a practical day-by-day study plan.

Subject: {subject}
Exam Date: {exam_date}
Hours Per Day: {hours}
"""
    return ask_ollama(prompt)