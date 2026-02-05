"""
Tests for API endpoints
"""

import pytest
from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "timestamp" in data

def test_root_endpoint():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "version" in data

# Example GPS endpoint test
def test_gps_upload_invalid_file():
    """Test GPS upload with invalid file"""
    response = client.post(
        "/api/gps/upload?user_id=test_user",
        files={"file": ("test.txt", b"invalid data", "text/plain")}
    )
    # Should fail validation
    assert response.status_code in [400, 422, 500]

# Add more tests as needed
