from app.db.postgres import engine as pg_engine
from app.db.mongo_db import db as mongo_db
from app.db.redis_db import r as redis_client
from app.db.scylla import session as scylla_session

def test_postgres():
    try:
        conn = pg_engine.connect()
        print("[PostgreSQL] ✅ Connection successful!")
        conn.close()
    except Exception as e:
        print("[PostgreSQL] ❌ Connection failed:", e)

def test_mongo():
    try:
        collections = mongo_db.list_collection_names()
        print("[MongoDB] ✅ Connection successful! Collections:", collections)
    except Exception as e:
        print("[MongoDB] ❌ Connection failed:", e)

def test_redis():
    try:
        redis_client.set("test_key", "test_value")
        value = redis_client.get("test_key")
        if value == "test_value":
            print("[Redis] ✅ Connection successful!")
        else:
            print("[Redis] ❌ Connection failed: unable to set/get key")
    except Exception as e:
        print("[Redis] ❌ Connection failed:", e)

def test_scylla():
    try:
        rows = scylla_session.execute("SELECT release_version FROM system.local")
        for row in rows:
            print(f"[ScyllaDB] ✅ Connection successful! Version: {row.release_version}")
    except Exception as e:
        print("[ScyllaDB] ❌ Connection failed:", e)

if __name__ == "__main__":
    print("=== Testing All Database Connections ===")
    test_postgres()
    test_mongo()
    test_redis()
    test_scylla()
