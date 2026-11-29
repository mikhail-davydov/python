class ItemRepository:
    def __init__(self, items: list):
        self.items = items

    async def get_all(self) -> list:
        return self.items
