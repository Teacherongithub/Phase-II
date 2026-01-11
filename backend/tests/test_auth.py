import pytest
from fastapi import status

def test_register_user(client):
    """Test that a new user can register successfully."""
    response = client.post(
        "/api/auth/register",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "hashed_password": "testpassword123"
        }
    )
    assert response.status_code == status.HTTP_201_CREATED
    assert response.json()["message"] == "User created successfully"

def test_register_duplicate_email(client):
    """Test that registering with an existing email fails."""
    # Register the first time
    user_data = {
        "username": "user1",
        "email": "duplicate@example.com",
        "hashed_password": "password123"
    }
    client.post("/api/auth/register", json=user_data)
    
    # Try to register again with same email
    response = client.post("/api/auth/register", json=user_data)
    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert response.json()["detail"] == "Email already registered"

def test_login_success(client):
    """Test that a registered user can log in and receive a JWT."""
    # 1. Register the user
    client.post(
        "/api/auth/register",
        json={
            "username": "loginuser",
            "email": "login@example.com",
            "hashed_password": "securepassword"
        }
    )
    
    # 2. Attempt login (OAuth2 uses form data, not JSON)
    response = client.post(
        "/api/auth/login",
        data={"username": "loginuser", "password": "securepassword"}
    )
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"