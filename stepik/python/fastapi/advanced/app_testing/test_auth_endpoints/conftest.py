from datetime import datetime, timedelta

import jwt
import pytest
from fastapi.testclient import TestClient

from app.main import app

SECRET_KEY = "your-secret-key"
ALGORITHM = "HS256"


@pytest.fixture
def test_user_token():
    def _create_token(username: str, role: str = "user",
                      expire_delta: timedelta = timedelta(hours=1)):
        payload = {
            "sub": username,
            "role": role,
            "exp": datetime.now() + expire_delta
        }
        return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

    return _create_token


@pytest.fixture
def test_client():
    return TestClient(app)
