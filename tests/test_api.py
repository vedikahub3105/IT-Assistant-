import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


def login(client, email, password):
    response = client.post("/api/v1/auth/login", json={"email": email, "password": password})
    assert response.status_code == 200
    return {"Authorization": f"Bearer {response.json()['access_token']}"}


def test_health(client):
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_role_and_ownership_controls(client):
    employee_headers = login(client, "employee@itassist.local", "employee123")
    admin_headers = login(client, "admin@itassist.local", "admin123")

    me = client.get("/api/v1/users/me", headers=employee_headers)
    assert me.status_code == 200
    assert me.json()["role"] == "Employee"

    admin_docs = client.get("/api/v1/documents", headers=employee_headers)
    assert admin_docs.status_code == 403

    admin_view = client.get("/api/v1/admin/metrics", headers=admin_headers)
    assert admin_view.status_code == 200


def test_chat_and_ticket_flow(client):
    headers = login(client, "employee@itassist.local", "employee123")
    chat = client.post("/api/v1/chat/messages", headers=headers, json={"message": "My Wi-Fi keeps disconnecting"})
    assert chat.status_code == 200
    conversation_id = chat.json()["conversation_id"]

    ticket = client.post("/api/v1/tickets", headers=headers, json={
        "conversation_id": conversation_id,
        "title": "Wi-Fi disconnection",
        "description": "The Wi-Fi disconnects repeatedly.",
        "category": "Network",
        "priority": "Medium",
    })
    assert ticket.status_code == 200
    ticket_id = ticket.json()["ticket_id"]

    own_tickets = client.get("/api/v1/tickets", headers=headers)
    assert ticket_id in [item["ticket_id"] for item in own_tickets.json()] 
