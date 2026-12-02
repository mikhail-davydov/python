def test_admin_endpoint_with_admin_role(test_client, test_user_token):
    token = test_user_token(username="adminuser", role="admin")
    response = test_client.get("/admin", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert response.json() == {
        "message": "This is an admin-only endpoint",
        "user": {"username": "adminuser", "role": "admin"}
    }


def test_admin_endpoint_with_user_role(test_client, test_user_token):
    token = test_user_token(username="regularuser", role="user")
    response = test_client.get("/admin", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 403
    assert response.json() == {"detail": "Admin access required"}


def test_admin_endpoint_with_editor_role(test_client, test_user_token):
    token = test_user_token(username="editoruser", role="editor")
    response = test_client.get("/admin", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 403
    assert response.json() == {"detail": "Admin access required"}


def test_editor_endpoint_with_editor_role(test_client, test_user_token):
    token = test_user_token(username="editoruser", role="editor")
    response = test_client.get("/editor", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert response.json() == {
        "message": "This is an editor-only endpoint",
        "user": {"username": "editoruser", "role": "editor"}
    }


def test_editor_endpoint_with_admin_role(test_client, test_user_token):
    token = test_user_token(username="adminuser", role="admin")
    response = test_client.get("/editor", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 403
    assert response.json() == {"detail": "Editor access required"}


def test_endpoint_with_missing_role(test_client, test_user_token):
    token = test_user_token(username="noroleuser", role=None)
    response = test_client.get("/admin", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 401
    assert response.json() == {"detail": "Invalid token"}


def test_admin_endpoint_with_invalid_role(test_client, test_user_token):
    token = test_user_token(username="invaliduser", role="invalid_role")
    response = test_client.get("/admin", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 403
    assert response.json() == {"detail": "Admin access required"}
