import pytest
from fastapi import Depends, FastAPI
from fastapi.security import OAuth2PasswordBearer
from fastapi.testclient import TestClient

app = FastAPI()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl='token')


@app.get('/profile')
def profile(token: str = Depends(oauth2_scheme)):
    return {'token': token}


@pytest.fixture
def client():
    return TestClient(app)


def test_profile_without_token_returns_401(client):
    response = client.get('/profile')
    assert response.status_code == 401
    assert response.json() == {'detail': 'Not authenticated'}
