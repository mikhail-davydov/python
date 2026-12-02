import httpx
from fastapi import FastAPI

app = FastAPI()


async def fetch_user_data(user_id: int) -> dict:
    async with httpx.AsyncClient() as client:
        response = await client.get(f"https://api.example.com/users/{user_id}")
        return response.json()


@app.get("/users/{user_id}")
async def read_user(user_id: int):
    data = await fetch_user_data(user_id)
    return {"user_id": user_id, "data": data}
