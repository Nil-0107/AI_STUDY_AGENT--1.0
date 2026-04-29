import streamlit as st
import requests

API_URL = "http://localhost:8001"

st.set_page_config(page_title="AI Study Agent", page_icon="📚", layout="wide")


def render_chat():
    st.header("💬 AI Study Chat")

    # Fetch history directly from SQLite via FastAPI
    try:
        history_response = requests.get(f"{API_URL}/chat/history")
        
        if history_response.status_code == 200:
            history = history_response.json()
            for msg in history:
                with st.chat_message(msg["role"]):
                    st.markdown(msg["content"])
        else:
            st.warning(f"Could not load chat history: {history_response.status_code} - {history_response.text}")

    except Exception as e:
        st.warning(f"Could not load chat history: {str(e)}")

    if prompt := st.chat_input("Ask a study question..."):
        st.chat_message("user").markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    res = requests.post(
                        f"{API_URL}/chat/",
                        json={"prompt": prompt}
                    )

                    if res.status_code == 200:
                        data = res.json()
                        st.markdown(data["response"])
                        st.rerun()  # Refresh to pull updated history from DB

                    else:
                        st.error(f"API Error: {res.status_code} - {res.text}")

                except Exception as e:
                    st.error(f"Backend connection failed: {str(e)}")


def render_pdf_summary():
    st.header("📄 PDF Summarizer")
    uploaded_file = st.file_uploader("Upload PDF Notes", type=["pdf"])

    if uploaded_file and st.button("Generate Summary"):
        with st.spinner("Reading document..."):
            try:
                files = {
                    "file": (
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                        "application/pdf"
                    )
                }

                res = requests.post(
                    f"{API_URL}/document/upload",
                    files=files
                )

                if res.status_code == 200:
                    st.success("Summary Generated!")
                    st.info(res.json()["summary"])

                else:
                    st.error(f"API Error: {res.status_code} - {res.text}")

            except Exception as e:
                st.error(f"Backend connection failed: {str(e)}")


def render_quiz():
    st.header("🧠 Quiz Generator")

    topic = st.text_input("Topic:")
    difficulty = st.selectbox("Difficulty:", ["Easy", "Medium", "Hard"])
    num = st.slider("Questions:", 1, 10, 3)

    if st.button("Generate") and topic:
        with st.spinner("Generating..."):
            try:
                payload = {
                    "topic": topic,
                    "difficulty": difficulty,
                    "num_questions": num
                }

                res = requests.post(
                    f"{API_URL}/quiz/generate",
                    json=payload
                )

                if res.status_code == 200:
                    st.write(res.json()["quiz_content"])

                else:
                    st.error(f"API Error: {res.status_code} - {res.text}")

            except Exception as e:
                st.error(f"Backend connection failed: {str(e)}")


def render_planner():
    st.header("📅 Study Planner")

    subject = st.text_input("Subject:")
    date = st.date_input("Exam Date:")
    hours = st.number_input("Hours/day:", 1, 12, 2)

    if st.button("Create Plan") and subject:
        with st.spinner("Planning..."):
            try:
                payload = {
                    "subject": subject,
                    "exam_date": str(date),
                    "hours_per_day": hours
                }

                res = requests.post(
                    f"{API_URL}/planner/create",
                    json=payload
                )

                if res.status_code == 200:
                    st.write(res.json()["plan_content"])

                else:
                    st.error(f"API Error: {res.status_code} - {res.text}")

            except Exception as e:
                st.error(f"Backend connection failed: {str(e)}")


# Navigation
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Menu",
    ["💬 Chat", "📄 Document", "🧠 Quiz", "📅 Planner"]
)

if page == "💬 Chat":
    render_chat()

elif page == "📄 Document":
    render_pdf_summary()

elif page == "🧠 Quiz":
    render_quiz()

elif page == "📅 Planner":
    render_planner()