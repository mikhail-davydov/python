import pytest
import pytest_asyncio
from fastapi import FastAPI, HTTPException
from httpx import ASGITransport, AsyncClient

app = FastAPI()
ITEMS = {}


@app.post('/items', status_code=201)
async def create_item(item: dict):
    item_id = len(ITEMS) + 1
    created = {'id': item_id, 'name': item['name'], 'price': item['price']}
    ITEMS[item_id] = created
    return created


@app.get('/items/{item_id}')
async def get_item(item_id: int):
    if item_id not in ITEMS:
        raise HTTPException(status_code=404, detail='Item not found')
    return ITEMS[item_id]


@pytest_asyncio.fixture
async def client():
    ITEMS.clear()
    async with AsyncClient(
            transport=ASGITransport(app=app),
            base_url='http://test'
    ) as test_client:
        yield test_client
    ITEMS.clear()


@pytest.mark.asyncio
async def test_create_and_get_item(client):
    payload = {'name': 'Keyboard', 'price': 75.5}

    create_response = await client.post('/items', json=payload)
    assert create_response.status_code == 201
    created = create_response.json()
    assert created == {'id': 1, 'name': 'Keyboard', 'price': 75.5}

    item_id = created['id']
    get_response = await client.get(f'/items/{item_id}')
    assert get_response.status_code == 200
    assert get_response.json() == created
