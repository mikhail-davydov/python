import pytest
import pytest_asyncio
from fastapi import FastAPI, HTTPException, Response
from httpx import ASGITransport, AsyncClient

app = FastAPI()
ITEMS = {}


@app.delete('/items/{item_id}', status_code=204)
async def delete_item(item_id: int):
    if item_id not in ITEMS:
        raise HTTPException(status_code=404, detail='Item not found')
    del ITEMS[item_id]
    return Response(status_code=204)


@app.get('/items/{item_id}')
async def get_item(item_id: int):
    if item_id not in ITEMS:
        raise HTTPException(status_code=404, detail='Item not found')
    return ITEMS[item_id]


@pytest_asyncio.fixture
async def client():
    ITEMS.clear()
    ITEMS[1] = {'id': 1, 'name': 'Keyboard'}
    async with AsyncClient(
            transport=ASGITransport(app=app),
            base_url='http://test'
    ) as test_client:
        yield test_client
    ITEMS.clear()


@pytest.mark.asyncio
async def test_delete_item(client):
    response = await client.delete('/items/1')
    assert response.status_code == 204

    response = await client.get('/items/1')
    assert response.status_code == 404
    assert response.json() == {'detail': 'Item not found'}
