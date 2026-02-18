import pytest
from fastapi.testclient import TestClient
from core.engine import app

client = TestClient(app)

def test_get_documents():
    response = client.get("/documents")
    assert response.status_code == 200
    assert "documents" in response.json()

def test_get_document_details():
    response = client.get("/documents/123")
    assert response.status_code == 200
    assert "document" in response.json()

def test_create_document():
    document_data = {
        "title": "Test Document",
        "content": "This is a test document."
    }
    response = client.post("/documents", json=document_data)
    assert response.status_code == 201
    assert "id" in response.json()

def test_update_document():
    document_id = "123"
    update_data = {
        "title": "Updated Test Document"
    }
    response = client.put(f"/documents/{document_id}", json=update_data)
    assert response.status_code == 200
    assert "id" in response.json()

def test_delete_document():
    document_id = "123"
    response = client.delete(f"/documents/{document_id}")
    assert response.status_code == 204