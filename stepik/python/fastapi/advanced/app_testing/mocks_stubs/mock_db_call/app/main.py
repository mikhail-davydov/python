from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

app = FastAPI()


# Определяем базовый класс для моделей ORM
class Base(DeclarativeBase):
    pass


# Модель User
class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column()
    email: Mapped[str] = mapped_column()


# Настройка базы данных (в реальном приложении подключается настоящая БД)
engine = create_async_engine("sqlite+aiosqlite:///:memory:", echo=True)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)


async def get_db() -> AsyncSession:
    async with AsyncSessionLocal() as session:
        yield session


async def get_user_from_db(session: AsyncSession, user_id: int) -> dict:
    user = await session.get(User, user_id)
    return {"name": user.name, "email": user.email} if user else None


@app.get("/users/{user_id}")
async def read_user(user_id: int, db: AsyncSession = Depends(get_db)):
    user = await get_user_from_db(db, user_id)
    return {"user_id": user_id, "data": user}
