import os
import requests

BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:8000")

def test_health():
    r = requests.get(f"{BASE_URL}/health", timeout=5)
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

def test_create_list_get_delete_user_happy_path():
    # Create
    payload = {"name": "Sheetal QA", "email": "sheetal.qa@example.com"}
    r = requests.post(f"{BASE_URL}/users", json=payload, timeout=5)
    assert r.status_code == 201
    created = r.json()
    assert created["id"] > 0
    assert created["name"] == payload["name"]
    assert created["email"] == payload["email"]

    user_id = created["id"]

    # List
    r = requests.get(f"{BASE_URL}/users", timeout=5)
    assert r.status_code == 200
    users = r.json()
    assert any(u["id"] == user_id for u in users)

    # Get
    r = requests.get(f"{BASE_URL}/users/{user_id}", timeout=5)
    assert r.status_code == 200
    got = r.json()
    assert got["id"] == user_id

    # Delete
    r = requests.delete(f"{BASE_URL}/users/{user_id}", timeout=5)
    assert r.status_code == 204

    # Get again => 404
    r = requests.get(f"{BASE_URL}/users/{user_id}", timeout=5)
    assert r.status_code == 404
    assert r.json()["detail"] == "User not found"

def test_create_user_validation_errors():
    # invalid name + email
    payload = {"name": "A", "email": "x"}
    r = requests.post(f"{BASE_URL}/users", json=payload, timeout=5)
    assert r.status_code == 422
