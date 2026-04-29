from fastapi import APIRouter, HTTPException
import schemas, database, chains
import traceback

router = APIRouter(prefix="/quiz", tags=["Quiz"])


@router.post("/generate")
def create_quiz(request: schemas.QuizRequest):
    try:
        quiz_text = chains.generate_quiz(
            request.topic,
            request.difficulty,
            request.num_questions
        )

        database.add_quiz(request.topic, quiz_text)

        return {"quiz_content": quiz_text}

    except Exception:
        error_details = traceback.format_exc()
        print("FULL QUIZ ERROR:\n", error_details)
        raise HTTPException(status_code=500, detail=error_details)