from abc import ABC, abstractmethod


class CategoryRepository(ABC):
    """Абстрактный репозиторий категорий для внутреннего слоя приложения."""

    @abstractmethod
    async def get_by_id(self, category_id):
        """Получить категорию по идентификатору."""
        pass
