import requests
import json

BASE_URL = "http://127.0.0.1:5000"

def test_chat():
    print("\nTesting /api/chat...")
    try:
        response = requests.post(
            f"{BASE_URL}/api/chat",
            json={"message": "Hello Taribot, tell me about Cairo."},
            timeout=10
        )
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")
    except Exception as e:
        print(f"Error testing chat: {e}")

def test_auth_status():
    print("\nTesting /api/auth/status...")
    try:
        response = requests.get(f"{BASE_URL}/api/auth/status")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"Error testing auth status: {e}")

if __name__ == "__main__":
    test_auth_status()
    test_chat()
