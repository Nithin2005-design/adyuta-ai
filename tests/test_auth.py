def test_login_success(client):
    # First create a user
    user_data = {
        "name": "Test Auth User",
        "age": 30,
        "email": "auth@example.com",
        "password": "password123"
    }
    client.post("/users", json=user_data)

    # Then try to login
    response = client.post(
        "/auth/login",
        data={"username": "auth@example.com", "password": "password123"}
    )
    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"

def test_login_invalid_password(client):
    user_data = {
        "name": "Test Auth User 2",
        "age": 30,
        "email": "auth2@example.com",
        "password": "password123"
    }
    client.post("/users", json=user_data)

    response = client.post(
        "/auth/login",
        data={"username": "auth2@example.com", "password": "wrongpassword"}
    )
    assert response.status_code == 401
    assert response.json()["detail"] == "Incorrect email or password"

def test_login_invalid_email(client):
    response = client.post(
        "/auth/login",
        data={"username": "nonexistent@example.com", "password": "password123"}
    )
    assert response.status_code == 401
    assert response.json()["detail"] == "Incorrect email or password"

def test_access_protected_route_without_token(client):
    response = client.get("/users/me")
    assert response.status_code == 401

def test_access_protected_route_with_invalid_token(client):
    response = client.get(
        "/users/me",
        headers={"Authorization": "Bearer invalid_token_xyz"}
    )
    assert response.status_code == 401
