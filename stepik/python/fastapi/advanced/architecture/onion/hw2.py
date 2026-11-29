class CategoryService:
    """Сервис приложения для работы с категориями."""

    def __init__(self, repository):
        self.repository = repository

    async def exists(self, category_id):
        """Проверить, существует ли категория с указанным идентификатором."""
        category = await self.repository.get_by_id(category_id)
        return category is not None
