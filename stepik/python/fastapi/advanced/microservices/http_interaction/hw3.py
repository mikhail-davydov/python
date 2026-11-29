from typing import Any


class CategoryClient:
    def __init__(self, client: Any, base_url: str) -> None:
        self.client = client
        self.base_url = base_url

    async def get_category(self, category_id: int) -> dict[str, Any] | None:
        base_url = self.base_url.rstrip("/")
        url = f"{base_url}/categories/{category_id}"
        response = await self.client.get(url)
        if response.status_code == 200:
            return response.json()
        return None