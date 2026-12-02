import pytest
from fastapi import FastAPI, Query
from fastapi.testclient import TestClient

app = FastAPI()


@app.get('/reports')
def get_reports(limit: int = Query(default=5, ge=1, le=10)):
    return {'limit': limit}


@pytest.fixture
def client():
    return TestClient(app)


def test_reports_reject_invalid_limit(client):
    response = client.get('/reports', params={'limit': 0})
    assert response.status_code == 422
    data = response.json()
    assert 'detail' in data
    assert data['detail']
