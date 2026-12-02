import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field, ConfigDict
from sqlalchemy import Column, Integer, String, Float
from sqlalchemy import select
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase


# Контекстный менеджер для событий жизненного цикла
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Инициализация базы данных при запуске
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Очистка при завершении (например, закрытие соединений)
    await engine.dispose()


# Инициализация приложения с lifespan
app = FastAPI(lifespan=lifespan)


# Pydantic-схемы для валидации
class ItemCreate(BaseModel):
    name: str = Field(min_length=1)
    price: float = Field(ge=0)


class ItemOut(BaseModel):
    id: int
    name: str
    price: float
    model_config = ConfigDict(from_attributes=True)


# SQLAlchemy-модель
class Base(DeclarativeBase):
    pass


class Item(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True, unique=True)
    name = Column(String, index=True, nullable=False)
    price = Column(Float, nullable=False)


# Настройка базы данных
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///:memory:")
engine = create_async_engine(DATABASE_URL, echo=False)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)


# Зависимость для базы данных
async def get_db():
    async with AsyncSessionLocal() as db:
        yield db


# Эндпоинты
@app.get("/items/{item_id}", response_model=ItemOut)
async def get_item(item_id: int, db: AsyncSession = Depends(get_db)):
    item = (await db.execute(select(Item).filter(Item.id == item_id))).scalars().first()
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@app.post("/items", response_model=ItemOut)
async def create_item(item: ItemCreate, db: AsyncSession = Depends(get_db)):
    db_item = Item(name=item.name, price=item.price)
    db.add(db_item)
    await db.commit()
    await db.refresh(db_item)
    return db_item
