import pytest
from fastapi import FastAPI
from httpx import ASGITransport, AsyncClient

app = FastAPI()


@app.post('/tasks', status_code=201)
async def create_task(task: dict):
    return {'id': 1, 'title': task['title']}


@pytest.mark.asyncio
async def test_create_task():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.post("/tasks", json={"title": "Learn async tests"})

    assert response.status_code == 201
    assert response.json() == {"id": 1, "title": "Learn async tests"}
