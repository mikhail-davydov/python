import os

from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field, ConfigDict
from sqlalchemy import Column, Integer, String, Float, create_engine
from sqlalchemy.orm import Session, DeclarativeBase, sessionmaker


# -------------------- Pydantic-схемы --------------------
# Модель входных данных.
class ItemCreate(BaseModel):
    name: str = Field(min_length=1)
    price: float = Field(ge=0)


# Модель ответа клиенту.
class ItemOut(BaseModel):
    id: int
    name: str
    price: float
    model_config = ConfigDict(from_attributes=True)


# -------------------- SQLAlchemy-модели -----------------
class Base(DeclarativeBase):
    pass


class Item(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    price = Column(Float, nullable=False)


# -------------------- Настройка БД ----------------------
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///default.db")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Создаём схему при старте.
Base.metadata.create_all(bind=engine)


# -------------------- DI: выдача сессии -----------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# -------------------- Приложение и эндпоинты ----------------
app = FastAPI()


@app.get("/items/{item_id}", response_model=ItemOut)
async def get_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == item_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@app.post("/items", response_model=ItemOut)
async def create_item(item: ItemCreate, db: Session = Depends(get_db)):
    db_item = Item(name=item.name, price=item.price)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item
