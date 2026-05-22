from fastapi import APIRouter
from app.schemas.task import TaskCreate
from app.services.priority_engine import PrioritySignals, compute_priority_score

router = APIRouter()


@router.get("/auth/microsoft/start")
def microsoft_auth_start() -> dict[str, str]:
    return {"status": "todo", "message": "Start OAuth redirect here"}


@router.post("/emails/sync")
def sync_emails() -> dict[str, str]:
    return {"status": "queued"}


@router.post("/tasks")
def create_task(payload: TaskCreate) -> dict:
    return {"status": "created", "task": payload.model_dump()}


@router.post("/tasks/prioritize")
def prioritize_task() -> dict:
    score, label = compute_priority_score(
        PrioritySignals(80, 90, 60, 75, 10, 30)
    )
    return {"score": score, "priority": label}


@router.get("/briefings/today")
def today_briefing() -> dict[str, str]:
    return {"briefing": "You have 3 high priority tasks and 2 urgent emails."}


@router.post("/chat/respond")
def chat_respond() -> dict[str, str]:
    return {"response": "How can I optimize your workflow today?"}
