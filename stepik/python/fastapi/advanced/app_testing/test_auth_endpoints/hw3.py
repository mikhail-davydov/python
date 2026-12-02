import pytest
from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import OAuth2PasswordBearer
from fastapi.testclient import TestClient

app = FastAPI()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl='token')


def get_current_user(token: str = Depends(oauth2_scheme)):
    if token != 'valid-token':
        raise HTTPException(status_code=401, detail='Invalid token')
    return {'username': 'alice'}


@app.get('/profile')
def profile(user=Depends(get_current_user)):
    return user


@pytest.fixture
def client():
    return TestClient(app)


def test_profile_with_invalid_token_returns_401(client):
    response = client.get('/profile', headers={'Authorization': 'Bearer wrong-token'})
    assert response.status_code == 401
    assert response.json() == {'detail': 'Invalid token'}
