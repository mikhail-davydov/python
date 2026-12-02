import pytest
from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import OAuth2PasswordBearer
from fastapi.testclient import TestClient

app = FastAPI()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl='token')
TOKENS = {'user-token': {'username': 'alice', 'role': 'user'}}


def get_current_user(token: str = Depends(oauth2_scheme)):
    if token not in TOKENS:
        raise HTTPException(status_code=401, detail='Invalid token')
    return TOKENS[token]


@app.get('/profile')
def profile(user=Depends(get_current_user)):
    return user


@pytest.fixture
def client():
    return TestClient(app)


def test_profile_with_valid_token(client):
    response = client.get(
        '/profile',
        headers={'Authorization': 'Bearer user-token'},
    )
    assert response.status_code == 200
    assert response.json() == {'username': 'alice', 'role': 'user'}
