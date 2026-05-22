from typing import Any
import httpx


class GraphClient:
    def __init__(self, token: str) -> None:
        self.token = token
        self.base_url = "https://graph.microsoft.com/v1.0"

    async def list_messages(self) -> list[dict[str, Any]]:
        headers = {"Authorization": f"Bearer {self.token}"}
        params = {"$top": 25, "$select": "id,subject,receivedDateTime,isRead,importance,from"}
        async with httpx.AsyncClient(timeout=20) as client:
            resp = await client.get(f"{self.base_url}/me/messages", headers=headers, params=params)
            resp.raise_for_status()
            data = resp.json()
            return data.get("value", [])
