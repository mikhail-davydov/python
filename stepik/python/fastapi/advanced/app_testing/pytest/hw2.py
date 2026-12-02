import pytest
from fastapi import FastAPI, Query
from fastapi.testclient import TestClient

app = FastAPI()


@app.get('/search')
def search(q: str, limit: int = Query(default=3, ge=1, le=5)):
    results = [f'{q}-{number}' for number in range(1, limit + 1)]
    return {'query': q, 'limit': limit, 'results': results}


@pytest.fixture
def client():
    return TestClient(app)


def test_search_with_query_params(client):
    response = client.get('/search', params={'q': 'fastapi', 'limit': 2})
    assert response.status_code == 200
    assert response.json() == {
        'query': 'fastapi',
        'limit': 2,
        'results': ['fastapi-1', 'fastapi-2'],
    }
