import pytest
from fastapi import FastAPI, Response
from fastapi.testclient import TestClient

app = FastAPI()


@app.get('/version')
def get_version(response: Response):
    response.headers['X-API-Version'] = '2.1'
    return {'service': 'catalog'}


@pytest.fixture
def client():
    return TestClient(app)


def test_version_endpoint(client):
    response = client.get('/version')
    assert response.status_code == 200
    assert response.json() == {'service': 'catalog'}
    assert '2.1' in response.headers['X-API-Version']
