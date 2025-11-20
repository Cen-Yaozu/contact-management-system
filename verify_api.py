import requests
import json
import uuid
import sys

BASE_URL = "http://127.0.0.1:5000/api"

def print_step(step_name):
    print(f"\n{'='*20} {step_name} {'='*20}")

def run_verification():
    # Generate unique user
    unique_id = str(uuid.uuid4())[:8]
    username = f"user_{unique_id}"
    password = "testpassword"
    
    session = requests.Session()
    headers = {}

    # 1. Register
    print_step("1. Register")
    reg_payload = {"username": username, "password": password}
    resp = session.post(f"{BASE_URL}/auth/register", json=reg_payload)
    print(f"Status: {resp.status_code}")
    print(f"Response: {resp.text}")
    if resp.status_code != 201:
        print("Registration failed. Exiting.")
        return

    # 2. Login
    print_step("2. Login")
    login_payload = {"username": username, "password": password}
    resp = session.post(f"{BASE_URL}/auth/login", json=login_payload)
    print(f"Status: {resp.status_code}")
    if resp.status_code != 200:
        print("Login failed. Exiting.")
        return
    
    token = resp.json().get('access_token')
    headers['Authorization'] = f"Bearer {token}"
    print("Login successful, token received.")

    # 3. Create Group
    print_step("3. Create Group")
    group_payload = {"name": "Test Family", "description": "Family members"}
    resp = session.post(f"{BASE_URL}/groups/", json=group_payload, headers=headers)
    print(f"Status: {resp.status_code}")
    print(f"Response: {resp.text}")
    
    if resp.status_code != 201:
        print("Create group failed.")
    else:
        group_id = resp.json().get('id')
        print(f"Group created with ID: {group_id}")

    # 4. Add Contact
    print_step("4. Add Contact")
    contact_payload = {
        "name": "John Doe",
        "phone": "1234567890",
        "email": "john@example.com",
        "group_id": group_id if 'group_id' in locals() else None,
        "address": "123 Main St",
        "region": "New York",
        "birthday": "1990-01-01"
    }
    resp = session.post(f"{BASE_URL}/contacts/", json=contact_payload, headers=headers)
    print(f"Status: {resp.status_code}")
    print(f"Response: {resp.text}")
    
    if resp.status_code == 201:
        contact_id = resp.json().get('id')
        print(f"Contact created with ID: {contact_id}")

    # 5. List Contacts
    print_step("5. List Contacts")
    resp = session.get(f"{BASE_URL}/contacts/", headers=headers)
    print(f"Status: {resp.status_code}")
    contacts = resp.json()
    print(f"Contacts found: {len(contacts)}")
    print(contacts)

    # 6. Search Contact
    print_step("6. Search Contact")
    resp = session.get(f"{BASE_URL}/contacts/search?q=John", headers=headers)
    print(f"Status: {resp.status_code}")
    print(f"Search Results: {resp.json()}")

    # 7. Stats
    print_step("7. Stats")
    resp = session.get(f"{BASE_URL}/stats/region-distribution", headers=headers)
    print(f"Region Stats Status: {resp.status_code}")
    print(f"Region Stats: {resp.json()}")

if __name__ == "__main__":
    try:
        run_verification()
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to server. Is it running?")
