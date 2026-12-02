import pytest
import pytest_asyncio
from fastapi import FastAPI
from httpx import ASGITransport, AsyncClient
from pydantic import BaseModel, Field

app = FastAPI()


class ItemCreate(BaseModel):
    name: str
    price: float = Field(ge=0)


@app.post('/items', status_code=201)
async def create_item(item: ItemCreate):
    return {'id': 1, **item.model_dump()}


@pytest_asyncio.fixture
async def client():
    async with AsyncClient(
            transport=ASGITransport(app=app),
            base_url='http://test'
    ) as test_client:
        yield test_client


@pytest.mark.asyncio
async def test_create_item_rejects_negative_price(client):
    response = await client.post('/items', json={'name': 'Keyboard', 'price': -1})

    assert response.status_code == 422

    data = response.json()
    assert 'detail' in data
    assert isinstance(data['detail'], list)
    assert len(data['detail']) > 0
