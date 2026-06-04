import pytest
from unittest.mock import patch
from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_get_jokes_success(client):
    mock_jokes = ["joke1", "joke2", "joke3"]
    with patch("app.get_random_jokes", return_value=mock_jokes):
        response = client.get("/api/jokes")
        assert response.status_code == 200
        data = response.get_json()
        assert data == mock_jokes
        assert response.content_type == "application/json"

def test_get_jokes_error(client):
    with patch("app.get_random_jokes", side_effect=ValueError("No jokes available")):
        response = client.get("/api/jokes")
        assert response.status_code == 500
        data = response.get_json()
        assert data == {"error": "No jokes available"}

def test_get_jokes_method_not_allowed(client):
    response = client.post("/api/jokes")
    assert response.status_code == 405