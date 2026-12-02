import pytest

from app.main import get_user_from_db, User


@pytest.mark.asyncio
async def test_get_user_from_db(mocker):
    mock_session = mocker.AsyncMock()
    mock_user = mocker.Mock()
    mock_user.name = "Alice"
    mock_user.email = "alice@example.com"
    mock_session.get.return_value = mock_user

    result = await get_user_from_db(mock_session, 1)

    assert result == {"name": "Alice", "email": "alice@example.com"}
    mock_session.get.assert_called_once_with(User, 1)
