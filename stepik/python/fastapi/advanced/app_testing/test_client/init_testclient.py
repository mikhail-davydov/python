from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/hello")
def say_hello():
    return {"message": "Hello, World!"}


client = TestClient(app)
response = client.get("/hello")
print(response.status_code)  # Получим - 200
print(response.json())  # Получим - {"message": "Hello, World!"}
