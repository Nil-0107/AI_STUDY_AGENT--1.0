from fastapi import APIRouter, HTTPException
import schemas, database, chains
import traceback

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("/")
def chat_with_ai(request: schemas.ChatRequest):
    try:
        ai_response = chains.answer_study_question(request.prompt)

        database.add_chat_message("user", request.prompt)
        database.add_chat_message("assistant", ai_response)

        return {"response": ai_response}

    except Exception:
        error_details = traceback.format_exc()
        print("FULL CHAT ERROR:\n", error_details)
        raise HTTPException(status_code=500, detail=error_details)


@router.get("/history")
def get_history():
    try:
        return database.get_chat_history()

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))