from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()


@app.get('/items/{item_id}')
def get_item(item_id: int):
    if item_id == 1:
        return {'id': 1, 'name': 'First'}
    raise HTTPException(status_code=404, detail='Item not found')


client = TestClient(app)


def test_missing_item_returns_404():
    response = client.get('/items/2')
    assert response.status_code == 404
    assert response.json()['detail'] == 'Item not found'
