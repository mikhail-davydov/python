import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

# Импортируем объекты из приложения: сам app, DI-функцию и модели
from app.main import app, get_db, Base, Item


# -------- Движок для ТЕКУЩЕГО теста (in-memory + StaticPool) --------
@pytest.fixture(scope="function")
def test_engine():
    engine = create_engine(
        "sqlite+pysqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,  # <-- гарантирует одно соединение для всей БД в этом тесте
    )
    Base.metadata.create_all(bind=engine)  # создаём таблицы на ЭТОМ движке
    try:
        yield engine
    finally:
        engine.dispose()


# -------- Сессия к тестовому движку --------
@pytest.fixture(scope="function")
def db_session(test_engine):
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


# -------- Клиент с переопределённым get_db --------
@pytest.fixture(scope="function")
def client(db_session):
    # Переопределяем зависимость get_db так, чтобы эндпоинты использовали ТЕКУЩУЮ тестовую сессию.
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    try:
        with TestClient(app) as c:
            yield c
    finally:
        # Чистим переопределения, чтобы тесты не влияли друг на друга.
        app.dependency_overrides.clear()


# -------- Быстрые тестовые данные --------
@pytest.fixture
def setup_test_data(db_session):
    db_session.add_all(
        [
            Item(id=1, name="Laptop", price=999.99),
            Item(id=2, name="Phone", price=499.99),
        ]
    )
    db_session.commit()
    yield
