import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()
ITEMS = []


@app.get('/items')
def get_items():
    return ITEMS


@app.post('/items', status_code=201)
def create_item(item: dict):
    created = {'id': len(ITEMS) + 1, 'name': item['name']}
    ITEMS.append(created)
    return created


@pytest.fixture
def client():
    ITEMS.clear()
    with TestClient(app) as test_client:
        yield test_client
    ITEMS.clear()


def test_created_item_exists_only_in_current_test(client):
    response = client.get('/items')
    assert response.status_code == 200
    assert response.json() == []

    response = client.post('/items', json={'name': 'Test note'})
    assert response.status_code == 201
    assert response.json() == {'id': 1, 'name': 'Test note'}

    response = client.get('/items')
    assert response.status_code == 200
    assert response.json() == [{'id': 1, 'name': 'Test note'}]
