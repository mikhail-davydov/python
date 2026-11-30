from fastapi import FastAPI

app = FastAPI()

cache: dict[int, dict] = {}


@app.get("/items/{item_id}")
def get_item(item_id: int) -> dict:
    if item_id in cache:
        return cache[item_id]

    item = {"id": item_id, "name": f"Item {item_id}"}
    cache[item_id] = item
    return item
