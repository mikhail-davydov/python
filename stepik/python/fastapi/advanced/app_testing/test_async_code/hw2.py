import pytest
from fastapi import FastAPI
from httpx import ASGITransport, AsyncClient

app = FastAPI()


@app.get('/users/{user_id}')
async def get_user(user_id: int):
    return {'id': user_id, 'name': f'User {user_id}'}


@pytest.mark.asyncio
async def test_get_user_by_id():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url='http://test') as client:
        response = await client.get('/users/7')

    assert response.status_code == 200
    assert response.json() == {'id': 7, 'name': 'User 7'}
