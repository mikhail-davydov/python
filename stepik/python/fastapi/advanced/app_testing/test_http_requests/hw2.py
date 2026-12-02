import pytest
import pytest_asyncio
from fastapi import FastAPI, HTTPException
from httpx import ASGITransport, AsyncClient

app = FastAPI()
ITEMS = {}


@app.put('/items/{item_id}')
async def update_item(item_id: int, item: dict):
    if item_id not in ITEMS:
        raise HTTPException(status_code=404, detail='Item not found')
    ITEMS[item_id] = {
        'id': item_id,
        'name': item['name'],
        'price': item['price']
    }
    return ITEMS[item_id]


@app.get('/items/{item_id}')
async def get_item(item_id: int):
    if item_id not in ITEMS:
        raise HTTPException(status_code=404, detail='Item not found')
    return ITEMS[item_id]


@pytest_asyncio.fixture
async def client():
    ITEMS.clear()
    ITEMS[1] = {
        'id': 1,
        'name': 'Keyboard',
        'price': 75.5
    }
    async with AsyncClient(
            transport=ASGITransport(app=app),
            base_url='http://test'
    ) as test_client:
        yield test_client
    ITEMS.clear()


@pytest.mark.asyncio
async def test_update_item(client):
    payload = {'name': 'Updated keyboard', 'price': 80.0}
    expected = {'id': 1, 'name': 'Updated keyboard', 'price': 80.0}

    response = await client.put('/items/1', json=payload)
    assert response.status_code == 200
    assert response.json() == expected

    response = await client.get('/items/1')
    assert response.status_code == 200
    assert response.json() == expected
