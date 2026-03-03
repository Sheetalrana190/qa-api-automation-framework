import sys
import time
import requests

def main():
    if len(sys.argv) < 2:
        print("Usage: python scripts/wait_for_url.py <url> [timeout_seconds]")
        sys.exit(2)

    url = sys.argv[1]
    timeout = int(sys.argv[2]) if len(sys.argv) >= 3 else 20

    deadline = time.time() + timeout
    last_err = None
    while time.time() < deadline:
        try:
            r = requests.get(url, timeout=2)
            if r.status_code == 200:
                print("OK")
                return
        except Exception as e:
            last_err = e
        time.sleep(0.5)

    print(f"Timed out waiting for {url}. Last error: {last_err}")
    sys.exit(1)

if __name__ == "__main__":
    main()
