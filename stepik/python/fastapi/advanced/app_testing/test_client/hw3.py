from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get('/items/{item_id}')
def get_item(item_id: int):
    return {'id': item_id}


client = TestClient(app)


# Напишите test_get_item_by_id().
def test_get_item_by_id():
    response = client.get('/items/7')
    assert response.status_code == 200
    assert response.json() == {'id': 7}
