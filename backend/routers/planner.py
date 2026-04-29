from fastapi import APIRouter, HTTPException
import schemas, database, chains
import traceback

router = APIRouter(prefix="/planner", tags=["Planner"])


@router.post("/create")
def create_plan(request: schemas.PlannerRequest):
    try:
        plan_text = chains.create_study_plan(
            request.subject,
            request.exam_date,
            request.hours_per_day
        )

        database.add_study_plan(request.subject, plan_text)

        return {"plan_content": plan_text}

    except Exception:
        error_details = traceback.format_exc()
        print("FULL PLANNER ERROR:\n", error_details)
        raise HTTPException(status_code=500, detail=error_details)