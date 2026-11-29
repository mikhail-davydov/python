class ItemService:
    def __init__(self, repository):
        self.repository = repository

    async def list_titles(self):
        items = await self.repository.get_all()
        return [item["title"] for item in items]
