# app/db/scylla.py
import logging
import sys
from uuid import uuid4
from datetime import datetime

from app.config import SCYLLA_CONFIG

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

SCYLLA_ENABLED = True
session = None

# Only try to import Cassandra if Python < 3.12
if sys.version_info >= (3, 12):
    logger.warning(
        "Python 3.12+ detected. Cassandra driver C extensions and asyncore are incompatible. "
        "Scylla DB connection will be disabled."
    )
    SCYLLA_ENABLED = False
else:
    try:
        from cassandra.cluster import Cluster

        cluster = Cluster(SCYLLA_CONFIG['hosts'])
        session = cluster.connect()
        logger.info("Connected to Scylla cluster")
    except Exception as e:
        SCYLLA_ENABLED = False
        logger.error(f"Failed to connect to Scylla: {e}")


def init_scylla():
    global session
    if not SCYLLA_ENABLED:
        logger.warning("Scylla not initialized (disabled)")
        return

    # Create keyspace if not exists
    session.execute(f"""
        CREATE KEYSPACE IF NOT EXISTS {SCYLLA_CONFIG['keyspace']}
        WITH replication = {{ 'class': 'SimpleStrategy', 'replication_factor': 1 }}
    """)
    session.set_keyspace(SCYLLA_CONFIG['keyspace'])
    logger.info(f"Scylla keyspace '{SCYLLA_CONFIG['keyspace']}' initialized")


def log_event(user_id, event_type, details):
    if not SCYLLA_ENABLED or session is None:
        logger.warning(f"Skipped logging event for user {user_id}: {event_type}")
        return

    # Ensure table exists
    session.execute("""
        CREATE TABLE IF NOT EXISTS user_events (
            id UUID PRIMARY KEY,
            user_id int,
            event_type text,
            details text,
            created_at timestamp
        )
    """)

    # Insert event
    session.execute("""
        INSERT INTO user_events (id, user_id, event_type, details, created_at)
        VALUES (%s, %s, %s, %s, %s)
    """, (uuid4(), user_id, event_type, details, datetime.utcnow()))
    logger.info(f"Logged event for user {user_id}: {event_type}")


def get_scylla_session():
    return session