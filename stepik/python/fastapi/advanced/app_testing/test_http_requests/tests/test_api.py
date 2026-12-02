import pytest


@pytest.mark.asyncio
async def test_create_and_get_item(client):
    r = await client.post("/items", json={"name": "Apple", "price": 1.5})
    assert r.status_code == 200
    created = r.json()
    assert created["name"] == "Apple"
    assert created["price"] == 1.5
    assert "id" in created


@pytest.mark.asyncio
async def test_get_item_not_found(client):
    r = await client.get("/items/999999")
    assert r.status_code == 404
    assert r.json()["detail"] == "Item not found"


@pytest.mark.asyncio
async def test_update_item(client):
    r = await client.post("/items", json={"name": "Orange", "price": 3.0})
    assert r.status_code == 200
    created = r.json()

    r2 = await client.put(f"/items/{created['id']}", json={"name": "Orange Updated", "price": 3.5})
    assert r2.status_code == 200
    updated = r2.json()
    assert updated["name"] == "Orange Updated"
    assert updated["price"] == 3.5


@pytest.mark.asyncio
async def test_delete_item(client):
    r = await client.post("/items", json={"name": "Grape", "price": 4.0})
    assert r.status_code == 200
    created = r.json()

    r2 = await client.delete(f"/items/{created['id']}")
    assert r2.status_code == 204

    r3 = await client.get(f"/items/{created['id']}")
    assert r3.status_code == 404
    assert r3.json()["detail"] == "Item not found"


@pytest.mark.asyncio
async def test_get_all_items(client):
    await client.post("/items", json={"name": "Apple", "price": 1.5})
    await client.post("/items", json={"name": "Banana", "price": 2.0})

    r = await client.get("/items")
    assert r.status_code == 200
    items = r.json()
    assert len(items) > 1
    assert items[0]["name"] == "Apple"
    assert items[1]["name"] == "Banana"
