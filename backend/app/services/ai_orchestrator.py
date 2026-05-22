from typing import Any


class AIOrchestrator:
    async def summarize_email(self, subject: str, body: str) -> dict[str, Any]:
        return {
            "summary": f"Summary for: {subject}",
            "tasks": [],
            "deadlines": [],
            "followups": [],
        }
