from app.db import postgres
from app.db import mongo_db
from app.db import redis_db
from app.db import scylla
import json
from bson import ObjectId

def create_user(user_data: dict, profile_data: dict = None):
    import random, string

    while True:
        try:
            user_id = postgres.create_user(user_data)
            break
        except Exception as e:
            if "duplicate key value violates unique constraint" in str(e):
                suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))
                user_data["email"] = f"{user_data['email'].split('@')[0]}_{suffix}@{user_data['email'].split('@')[1]}"
            else:
                raise e

    if profile_data:
        profile_data["user_id"] = user_id
        profile_id = mongo_db.create_profile(profile_data)
    else:
        profile_id = None

    redis_db.cache_user_session(user_id, json.dumps({"logged_in": True}))
    scylla.init_scylla()
    scylla.log_event(user_id, "user_created", f"User {user_id} created")
    return user_id

def get_user(user_id: int):
    user = postgres.get_user(user_id)
    profile = mongo_db.get_profile_by_user_id(user_id)
    return {"user": user, "profile": profile}

def update_user(user_id: int, user_updates: dict = None, profile_updates: dict = None):
    if user_updates:
        postgres.update_user(user_id, user_updates)
    if profile_updates:
        mongo_db.update_profile_by_user_id(user_id, profile_updates)
    scylla.log_event(user_id, "user_updated", f"User {user_id} updated")

def delete_user(user_id: int):
    postgres.delete_user(user_id)
    mongo_db.delete_profile_by_user_id(user_id)
    redis_db.delete_user_session(user_id)
    scylla.log_event(user_id, "user_deleted", f"User {user_id} deleted")