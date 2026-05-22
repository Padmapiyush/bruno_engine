from datetime import datetime
from pydantic import BaseModel


class TaskCreate(BaseModel):
    title: str
    description: str = ""
    due_date: datetime | None = None
    source: str = "manual"
    urgency: int = 50
    category: str = "general"
    tags: list[str] = []


class TaskOut(BaseModel):
    id: int
    title: str
    description: str
    priority: str
    urgency: int
    status: str

    class Config:
        from_attributes = True
