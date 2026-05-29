"""API tests."""

import pytest
from fastapi.testclient import TestClient

from codesnippet_vault_pro.api.main import create_app


@pytest.fixture
def client():
    """Create test client."""
    app = create_app()
    return TestClient(app)


def test_root(client):
    """Test root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "name" in data
    assert "version" in data


def test_health_check(client):
    """Test health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_list_snippets(client):
    """Test list snippets endpoint."""
    response = client.get("/api/v1/snippets")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_create_snippet(client):
    """Test create snippet endpoint."""
    snippet_data = {
        "title": "Test Snippet",
        "code": "print('test')",
        "language": "python",
        "tags": ["test"],
    }
    response = client.post("/api/v1/snippets", json=snippet_data)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == snippet_data["title"]


def test_get_snippet(client):
    """Test get snippet endpoint."""
    response = client.get("/api/v1/snippets/1")
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert "title" in data


def test_get_snippet_not_found(client):
    """Test get non-existent snippet."""
    response = client.get("/api/v1/snippets/999")
    assert response.status_code == 404


def test_search_snippets(client):
    """Test search snippets endpoint."""
    response = client.get("/api/v1/search?q=python")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_list_tags(client):
    """Test list tags endpoint."""
    response = client.get("/api/v1/tags")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_list_teams(client):
    """Test list teams endpoint."""
    response = client.get("/api/v1/teams")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
