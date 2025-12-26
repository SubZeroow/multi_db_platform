# test_user.py
import json
from app.services import user_service

def main():
    user_id = user_service.create_user(
        {"username": "alice", "email": "alice@test.com", "password": "secret"},
        {"bio": "Hello, I'm Alice!", "preferences": {"theme": "dark"}}
    )
    print("User created:", user_id)

    user_data = user_service.get_user(user_id)
    print("User data:", json.dumps(user_data, default=str, indent=2))

    user_service.update_user(
        user_id,
        user_updates={"email": f"updated_alice_{user_id}@test.com"},
        profile_updates={"bio": "Updated bio", "preferences": {"theme": "light"}}
    )
    print("User updated")

    updated_user_data = user_service.get_user(user_id)
    print("Updated user data:", json.dumps(updated_user_data, default=str, indent=2))

    user_service.delete_user(user_id)
    print("User deleted")

if __name__ == "__main__":
    main()