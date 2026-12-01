from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.post('/items')
def create_item(item: dict):
    return {'id': 1, **item}


client = TestClient(app)


def test_create_item():
    response = client.post('/items', json={'name': 'Book'})
    assert response.status_code == 200
    assert response.json() == {'id': 1, 'name': 'Book'}
