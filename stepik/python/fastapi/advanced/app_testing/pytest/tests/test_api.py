import pytest
from fastapi.testclient import TestClient


def test_get_item_success(client: TestClient):
    """Проверяет успешное получение товара по id=1"""
    response = client.get("/items/1")
    assert response.status_code == 200, "Ожидался код состояния 200"
    assert response.json() == {"id": 1, "name": "Laptop", "price": 999.99}, "Неверный JSON-ответ"
    assert response.headers["content-type"] == "application/json", "Неверный Content-Type"


def test_get_item_not_found(client: TestClient):
    """Проверяет обработку ошибки для несуществующего товара"""
    response = client.get("/items/999")
    assert response.status_code == 404, "Ожидался код состояния 404"
    assert response.json() == {"detail": "Item not found"}, "Неверный JSON-ответ"
    assert "application/json" in response.headers["content-type"], "Неверный Content-Type"


@pytest.mark.usefixtures("setup_database")
def test_get_test_item(client: TestClient, test_item):
    """Проверяет получение тестового товара, добавленного через фикстуру"""
    response = client.get("/items/3")
    assert response.status_code == 200
    assert response.json() == test_item
