from fastapi import APIRouter, HTTPException
from app.models.schemas import AnswerRequest, InterviewRequest
from app.orchestrator.interview_orchestrator import InterviewOrchestrator

router = APIRouter()
orchestrator = InterviewOrchestrator()


@router.post("/start-interview")
def start_interview(request: InterviewRequest):
    if not request.role.strip() or not request.level.strip():
        raise HTTPException(status_code=400, detail="Role and level are required.")
    try:
        return orchestrator.start_interview(request.role.strip(), request.level.strip())
    except Exception as exc:
        raise HTTPException(status_code=502, detail=str(exc))


@router.post("/next-question")
async def next_question(request: AnswerRequest):
    if not request.answer.strip():
        raise HTTPException(status_code=400, detail="Answer is required.")
    try:
        return await orchestrator.next_question(request.session_id, request.answer.strip())
    except KeyError:
        raise HTTPException(status_code=404, detail="Interview session not found. Start a new interview.")
    except Exception as exc:
        raise HTTPException(status_code=502, detail=str(exc))