import pytest
from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()
PRODUCTION_ITEMS = [{'id': 99, 'name': 'Production item'}]


def get_items_repository():
    return PRODUCTION_ITEMS


@app.get('/items')
def get_items(items=Depends(get_items_repository)):
    return items


@pytest.fixture
def client():
    test_items = [{'id': 1, 'name': 'Test item'}]
    app.dependency_overrides[get_items_repository] = lambda: test_items
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


def test_items_use_test_repository(client):
    response = client.get('/items')
    assert response.status_code == 200
    assert response.json() == [{'id': 1, 'name': 'Test item'}]
