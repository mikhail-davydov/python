from fastapi import FastAPI

app = FastAPI()

cache: dict[int, dict] = {}


@app.put("/items/{item_id}")
def update_item(item_id: int, item: dict) -> dict:
    cache.pop(item_id, None)
    return {**item, "id": item_id}
