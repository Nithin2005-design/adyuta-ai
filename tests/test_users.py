def test_create_user(client):
    response = client.post(
        "/users",
        json={"name": "Alice", "age": 25, "email": "alice@example.com", "password": "password123"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Alice"
    assert data["age"] == 25
    assert data["email"] == "alice@example.com"
    assert "id" in data
    assert "password" not in data

def test_create_user_duplicate_email(client):
    client.post(
        "/users",
        json={"name": "Bob", "age": 30, "email": "bob@example.com", "password": "password123"},
    )
    response = client.post(
        "/users",
        json={"name": "Bob 2", "age": 31, "email": "bob@example.com", "password": "password123"},
    )
    assert response.status_code == 400

def test_create_user_validation_error(client):
    # Missing email
    response = client.post(
        "/users",
        json={"name": "Charlie", "age": 30, "password": "password123"},
    )
    assert response.status_code == 422
    
    # Invalid age
    response = client.post(
        "/users",
        json={"name": "Charlie", "age": -5, "email": "charlie@example.com", "password": "password123"},
    )
    assert response.status_code == 422

    # Password too short
    response = client.post(
        "/users",
        json={"name": "Charlie", "age": 30, "email": "charlie@example.com", "password": "short"},
    )
    assert response.status_code == 422

def get_auth_token(client, email="alice@example.com", password="password123"):
    response = client.post("/auth/login", data={"username": email, "password": password})
    return response.json()["access_token"]

def test_get_current_user(client):
    client.post(
        "/users",
        json={"name": "David", "age": 40, "email": "david@example.com", "password": "password123"},
    )
    token = get_auth_token(client, "david@example.com", "password123")
    
    response = client.get(
        "/users/me",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["email"] == "david@example.com"

def test_list_users(client):
    token = get_auth_token(client) # Alice should be in DB
    response = client.get(
        "/users",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_list_users_pagination(client):
    token = get_auth_token(client)
    # Get all users with limit 1
    response = client.get(
        "/users?skip=0&limit=1",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert len(response.json()) <= 1

def test_search_users(client):
    token = get_auth_token(client)
    response = client.get(
        "/users/search?age=25",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert all(user["age"] == 25 for user in data)

def test_update_user(client):
    # Create user to update
    response = client.post(
        "/users",
        json={"name": "Eve", "age": 22, "email": "eve@example.com", "password": "password123"},
    )
    user_id = response.json()["id"]
    token = get_auth_token(client, "eve@example.com", "password123")

    update_response = client.put(
        f"/users/{user_id}",
        json={"age": 23, "name": "Eve Smith"},
        headers={"Authorization": f"Bearer {token}"}
    )
    assert update_response.status_code == 200
    assert update_response.json()["age"] == 23
    assert update_response.json()["name"] == "Eve Smith"

def test_update_user_validation(client):
    # Create user to update
    response = client.post(
        "/users",
        json={"name": "Grace", "age": 22, "email": "grace@example.com", "password": "password123"},
    )
    user_id = response.json()["id"]
    token = get_auth_token(client, "grace@example.com", "password123")

    # Invalid age
    update_response = client.put(
        f"/users/{user_id}",
        json={"age": -5},
        headers={"Authorization": f"Bearer {token}"}
    )
    assert update_response.status_code == 422

    # Password too short
    update_response = client.put(
        f"/users/{user_id}",
        json={"password": "short"},
        headers={"Authorization": f"Bearer {token}"}
    )
    assert update_response.status_code == 422
    
def test_delete_user(client):
    # Create an admin/active user
    client.post(
        "/users",
        json={"name": "Admin", "age": 40, "email": "admin@example.com", "password": "password123"},
    )
    admin_token = get_auth_token(client, "admin@example.com", "password123")

    # Create user to delete
    response = client.post(
        "/users",
        json={"name": "Frank", "age": 50, "email": "frank@example.com", "password": "password123"},
    )
    user_id = response.json()["id"]
    token = get_auth_token(client, "frank@example.com", "password123")

    delete_response = client.delete(
        f"/users/{user_id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert delete_response.status_code == 204

    # Verify user is deleted using the admin token (active user)
    get_response = client.get(
        f"/users/{user_id}",
        headers={"Authorization": f"Bearer {admin_token}"}
    )
    assert get_response.status_code == 404
