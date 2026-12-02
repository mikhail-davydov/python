import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient


def create_app():
    app = FastAPI()
    items = []

    @app.get('/items')
    def get_items():
        return {'items': items, 'count': len(items)}

    return app


@pytest.fixture
def client():
    return TestClient(create_app())


def test_new_app_has_empty_items(client):
    response = client.get('/items')

    assert response.status_code == 200
    assert response.json() == {'items': [], 'count': 0}
