from fastapi.testclient import TestClient
from main import app
from bot_logic import EMERGENCY_NUMBER, FIRE_LIABILITY_WARNING

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "Chatbot Webhook Server is Running"}

def test_webhook_emergency():
    response = client.post("/webhook", json={"message": "I have an emergency leak!"})
    assert response.status_code == 200
    assert EMERGENCY_NUMBER in response.json()["reply"]

def test_webhook_fire():
    response = client.post("/webhook", json={"message": "My fire sprinkler is leaking"})
    assert response.status_code == 200
    assert "DO NOT provide any DIY advice" in response.json()["reply"]
    assert "fire protection" in response.json()["reply"].lower()

def test_webhook_plumbing():
    response = client.post("/webhook", json={"message": "My toilet is constantly running"})
    assert response.status_code == 200
    assert "Pro-Tip: Checking a Flapper" in response.json()["reply"]
    assert "schedule a service" in response.json()["reply"]

def test_webhook_default():
    response = client.post("/webhook", json={"message": "hello there"})
    assert response.status_code == 200
    reply = response.json()["reply"]
    assert "Welcome to Lange Plumbing & Fire Protection!" in reply
    assert "1. Plumbing" in reply
    assert "2. Fire" in reply
    assert "3. Emergency" in reply
