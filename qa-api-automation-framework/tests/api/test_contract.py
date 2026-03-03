import os
import requests

BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:8000")

def test_users_schema_contract_lightweight():
    # Contract-style test: verify keys exist and types are stable
    r = requests.get(f"{BASE_URL}/users", timeout=5)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    for u in data:
        assert set(u.keys()) == {"id", "name", "email"}
        assert isinstance(u["id"], int)
        assert isinstance(u["name"], str)
        assert isinstance(u["email"], str)
