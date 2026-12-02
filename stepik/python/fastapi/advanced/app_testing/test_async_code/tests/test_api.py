import pytest
from app.main import Item
from sqlalchemy import select


@pytest.mark.asyncio
async def test_create_and_get_item(client, async_sessionmaker):
    r = await client.post("/items", json={"name": "Apple", "price": 1.5})
    assert r.status_code == 200
    created = r.json()
    assert created["name"] == "Apple"
    assert created["price"] == 1.5
    assert "id" in created

    async with async_sessionmaker() as session:
        item = (await session.execute(select(Item).filter(Item.id == created["id"]))).scalars().first()
        assert item is not None
        assert item.name == "Apple"
        assert item.price == 1.5

    r2 = await client.get(f"/items/{created['id']}")
    assert r2.status_code == 200
    assert r2.json() == created


@pytest.mark.asyncio
async def test_get_item_not_found(client):
    r = await client.get("/items/999999")
    assert r.status_code == 404
    assert r.json()["detail"] == "Item not found"
