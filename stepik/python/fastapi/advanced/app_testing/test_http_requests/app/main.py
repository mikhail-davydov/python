import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends, HTTPException, status
from pydantic import BaseModel, Field, ConfigDict
from sqlalchemy import Column, Integer, String, Float
from sqlalchemy import select
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()


app = FastAPI(lifespan=lifespan)


class ItemCreate(BaseModel):
    name: str = Field(min_length=1)
    price: float = Field(ge=0, le=10000)


class ItemUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1)
    price: float | None = Field(default=None, ge=0, le=10000)


class ItemOut(BaseModel):
    id: int
    name: str
    price: float
    model_config = ConfigDict(from_attributes=True)


class Base(DeclarativeBase):
    pass


class Item(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True, unique=True)
    name = Column(String, index=True, nullable=False)
    price = Column(Float, nullable=False)


DATABASE_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///:memory:")
engine = create_async_engine(DATABASE_URL, echo=False)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)


async def get_db():
    async with AsyncSessionLocal() as db:
        yield db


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


@app.put("/items/{item_id}", response_model=ItemOut)
async def update_item(item_id: int, item: ItemUpdate, db: AsyncSession = Depends(get_db)):
    db_item = (await db.execute(select(Item).filter(Item.id == item_id))).scalars().first()
    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    if item.name:
        db_item.name = item.name
    if item.price is not None:
        db_item.price = item.price
    await db.commit()
    await db.refresh(db_item)
    return db_item


@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_item(item_id: int, db: AsyncSession = Depends(get_db)):
    db_item = (await db.execute(select(Item).filter(Item.id == item_id))).scalars().first()
    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    await db.delete(db_item)
    await db.commit()


@app.get("/items", response_model=list[ItemOut])
async def get_items(db: AsyncSession = Depends(get_db)):
    items = (await db.execute(select(Item))).scalars().all()
    return items
