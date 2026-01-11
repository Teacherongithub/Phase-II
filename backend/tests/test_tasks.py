import pytest
from fastapi import status

def test_create_task_unauthorized(client):
    """Test that creating a task without a token fails."""
    response = client.post(
        "/api/tasks/",
        json={"title": "Unauthorized Task", "description": "Should fail"}
    )
    assert response.status_code == status.HTTP_401_UNAUTHORIZED

def test_create_task_success(client):
    """Test creating a task with a valid user session."""
    # 1. Register and Login to get a token
    client.post("/api/auth/register", json={
        "username": "taskuser", "email": "task@example.com", "hashed_password": "password123"
    })
    login_res = client.post("/api/auth/login", data={
        "username": "taskuser", "password": "password123"
    })
    token = login_res.json()["access_token"]
    user_id = login_res.json()["user_id"]

    # 2. Create the task
    headers = {"Authorization": f"Bearer {token}"}
    response = client.post(
        "/api/tasks/",
        json={"title": "My First Task", "description": "Finish the hackathon"},
        headers=headers
    )
    
    assert response.status_code == status.HTTP_201_CREATED
    assert response.json()["title"] == "My First Task"
    assert response.json()["user_id"] == user_id

def test_get_user_tasks(client):
    """Test retrieving tasks specifically for the logged-in user."""
    # Login again (assuming user exists from previous test or conftest setup)
    login_res = client.post("/api/auth/login", data={
        "username": "taskuser", "password": "password123"
    })
    token = login_res.json()["access_token"]
    user_id = login_res.json()["user_id"]
    headers = {"Authorization": f"Bearer {token}"}

    # Fetch tasks
    response = client.get(f"/api/tasks/{user_id}", headers=headers)
    assert response.status_code == status.HTTP_200_OK
    assert isinstance(response.json(), list)