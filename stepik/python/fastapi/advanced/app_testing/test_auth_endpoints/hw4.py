import pytest
from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import OAuth2PasswordBearer
from fastapi.testclient import TestClient

app = FastAPI()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl='token')
TOKENS = {
    'user-token': {'username': 'alice', 'role': 'user'},
    'admin-token': {'username': 'root', 'role': 'admin'},
}


def get_current_user(token: str = Depends(oauth2_scheme)):
    if token not in TOKENS:
        raise HTTPException(status_code=401, detail='Invalid token')
    return TOKENS[token]


@app.get('/admin')
def admin(user=Depends(get_current_user)):
    if user['role'] != 'admin':
        raise HTTPException(status_code=403, detail='Admin access required')
    return {'message': 'Welcome, admin'}


@pytest.fixture
def client():
    return TestClient(app)


def test_admin_endpoint_checks_role(client):
    response = client.get('/admin', headers={'Authorization': 'Bearer user-token'})
    assert response.status_code == 403
    assert response.json() == {'detail': 'Admin access required'}

    response = client.get('/admin', headers={'Authorization': 'Bearer admin-token'})
    assert response.status_code == 200
    assert response.json() == {'message': 'Welcome, admin'}
