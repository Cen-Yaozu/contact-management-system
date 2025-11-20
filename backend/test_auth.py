import requests
import json

BASE_URL = "http://127.0.0.1:5000/api/auth"

def test_auth():
    # 1. Register
    print("Testing Registration...")
    reg_data = {"username": "testuser", "password": "password123"}
    try:
        resp = requests.post(f"{BASE_URL}/register", json=reg_data)
        print(f"Register Status: {resp.status_code}")
        print(f"Register Response: {resp.text}")
    except Exception as e:
        print(f"Register Failed: {e}")

    # 2. Login
    print("\nTesting Login...")
    login_data = {"username": "testuser", "password": "password123"}
    try:
        resp = requests.post(f"{BASE_URL}/login", json=login_data)
        print(f"Login Status: {resp.status_code}")
        print(f"Login Response: {resp.json()}")
        
        if resp.status_code == 200:
            token = resp.json().get('access_token')
            print(f"\nGot Token: {token[:20]}...")
    except Exception as e:
        print(f"Login Failed: {e}")

if __name__ == "__main__":
    test_auth()
