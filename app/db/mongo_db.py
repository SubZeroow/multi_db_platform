from pymongo import MongoClient
from app.config import MONGO_CONFIG
from bson import ObjectId

client = MongoClient(
    MONGO_CONFIG["uri"],
    serverSelectionTimeoutMS=3000
)

db = client[MONGO_CONFIG["db_name"]]

def check_mongo():
    client.admin.command("ping")

# --- CRUD Functions ---

def create_profile(profile_data: dict):
    result = db.profiles.insert_one(profile_data)
    return str(result.inserted_id)

def get_profile(profile_id):
    return db.profiles.find_one({"_id": ObjectId(profile_id)})

def get_profile_by_user_id(user_id):
    return db.profiles.find_one({"user_id": user_id})

def update_profile(profile_id, update_data: dict):
    db.profiles.update_one({"_id": ObjectId(profile_id)}, {"$set": update_data})

def update_profile_by_user_id(user_id, updates):
    db.profiles.update_one({"user_id": user_id}, {"$set": updates})

def delete_profile(profile_id):
    db.profiles.delete_one({"_id": ObjectId(profile_id)})

def delete_profile_by_user_id(user_id):
    db.profiles.delete_one({"user_id": user_id})