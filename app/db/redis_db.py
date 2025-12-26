import redis
import json
from app.config import REDIS_CONFIG

r = redis.Redis(
    host=REDIS_CONFIG['host'],
    port=REDIS_CONFIG['port'],
    decode_responses=True,
    socket_connect_timeout=3
)


def check_redis():
    return r.ping()


def cache_user_session(user_id, session_data: dict):
    # Serialize dict to JSON string
    r.set(f"session:{user_id}", json.dumps(session_data))


def get_user_session(user_id):
    data = r.get(f"session:{user_id}")
    if data:
        return json.loads(data) 
    return None


def delete_user_session(user_id):
    r.delete(f"session:{user_id}")