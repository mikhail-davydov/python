from unittest.mock import patch, AsyncMock, Mock

import pytest
from app.main import fetch_user_data


@pytest.mark.asyncio
async def test_read_user(test_client):
    with patch("app.main.fetch_user_data", new_callable=AsyncMock) as mock_fetch_user_data:
        mock_fetch_user_data.return_value = {"name": "Alice", "email": "alice@example.com"}

        response = test_client.get("/users/1")

        assert response.status_code == 200
        assert response.json() == {
            "user_id": 1,
            "data": {"name": "Alice", "email": "alice@example.com"}
        }
        mock_fetch_user_data.assert_called_once_with(1)


@pytest.mark.asyncio
async def test_fetch_user_data():
    with patch("httpx.AsyncClient.get", new_callable=AsyncMock) as mock_get:
        mock_response = Mock()
        mock_response.json.return_value = {"name": "Alice", "email": "alice@example.com"}
        mock_get.return_value = mock_response

        result = await fetch_user_data(1)

        assert result == {"name": "Alice", "email": "alice@example.com"}
        mock_get.assert_called_once_with("https://api.example.com/users/1")
