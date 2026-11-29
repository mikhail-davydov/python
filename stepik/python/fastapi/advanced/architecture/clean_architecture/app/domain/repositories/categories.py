from abc import ABC, abstractmethod
from typing import List, Optional
from app.domain.models.category import Category # Работаем с чистой доменной моделью

class ICategoryRepository(ABC):
    """
    Интерфейс репозитория для сущности Category.
    Определяет контракт для работы с данными категорий.
    """
    @abstractmethod
    async def get_by_id(self, category_id: int) -> Optional[Category]:
        pass

    @abstractmethod
    async def get_by_name(self, name: str) -> Optional[Category]:
        pass

    @abstractmethod
    async def get_all(self, skip: int = 0, limit: int = 100) -> List[Category]:
        pass

    @abstractmethod
    async def create(self, category: Category) -> Category:
        pass