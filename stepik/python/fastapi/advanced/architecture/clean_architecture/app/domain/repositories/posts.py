from abc import ABC, abstractmethod
from typing import List, Optional
from app.domain.models.post import Post  # Работаем с чистой доменной моделью


class IPostRepository(ABC):
    """
    Интерфейс репозитория для сущности Post.
    Определяет контракт для работы с данными постов.
    """

    @abstractmethod
    async def get_by_id(self, post_id: int) -> Optional[Post]:
        pass

    @abstractmethod
    async def get_all(self, skip: int = 0, limit: int = 100) -> List[Post]:
        pass

    @abstractmethod
    async def create(self, post: Post) -> Post:
        pass
