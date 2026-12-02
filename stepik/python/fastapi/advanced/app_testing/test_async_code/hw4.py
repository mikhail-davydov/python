import pytest
from fastapi import FastAPI, HTTPException
from httpx import ASGITransport, AsyncClient

app = FastAPI()


@app.get('/items/{item_id}')
async def get_item(item_id: int):
    if item_id == 1:
        return {'id': 1, 'name': 'Keyboard'}
    raise HTTPException(status_code=404, detail='Item not found')


@pytest.mark.asyncio
async def test_missing_item_returns_404():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/items/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Item not found"}
