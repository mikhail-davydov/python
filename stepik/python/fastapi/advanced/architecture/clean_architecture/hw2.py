class GetCategoryUseCase:
    def __init__(self, repository):
        self.repository = repository

    async def execute(self, category_id):
        return await self.repository.get_by_id(category_id)
