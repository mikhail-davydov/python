import pytest
from fastapi.testclient import TestClient

from app.main import app, fake_items_db


@pytest.fixture(scope="module")
def client():
    """Фикстура для создания TestClient"""
    return TestClient(app)


@pytest.fixture
def test_item():
    """Фикстура для тестового товара"""
    return {"id": 3, "name": "Tablet", "price": 299.99}


@pytest.fixture
def setup_database():
    """Фикстура для подготовки и очистки базы данных"""
    original_data = fake_items_db.copy()
    fake_items_db.append({"id": 3, "name": "Tablet", "price": 299.99})
    yield
    fake_items_db.clear()
    fake_items_db.extend(original_data)
