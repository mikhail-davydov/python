import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()

ITEMS = [
    {'id': 1, 'name': 'Keyboard'},
    {'id': 2, 'name': 'Mouse'},
]


@app.get('/items')
def get_items():
    return {'items': ITEMS, 'count': len(ITEMS)}


@pytest.fixture
def client():
    return TestClient(app)


def test_get_items(client):
    response = client.get('/items')
    assert response.status_code == 200
    assert response.json() == {
        'items': [
            {'id': 1, 'name': 'Keyboard'},
            {'id': 2, 'name': 'Mouse'},
        ],
        'count': 2,
    }
