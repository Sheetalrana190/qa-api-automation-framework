import os
import time
import requests
import pytest

BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:8000")

def wait_for_health(timeout_s: int = 20) -> None:
    deadline = time.time() + timeout_s
    last_err = None
    while time.time() < deadline:
        try:
            r = requests.get(f"{BASE_URL}/health", timeout=2)
            if r.status_code == 200:
                return
        except Exception as e:
            last_err = e
        time.sleep(0.5)
    raise RuntimeError(f"API not healthy at {BASE_URL}. Last error: {last_err}")

@pytest.fixture(scope="session", autouse=True)
def _ensure_api_is_up():
    wait_for_health()
    yield
