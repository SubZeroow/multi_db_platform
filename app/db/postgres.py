from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String
from sqlalchemy.orm import sessionmaker
from app.config import POSTGRES_CONFIG

DATABASE_URL = (
    f"postgresql+psycopg2://{POSTGRES_CONFIG['user']}:"
    f"{POSTGRES_CONFIG['password']}@{POSTGRES_CONFIG['host']}:"
    f"{POSTGRES_CONFIG['port']}/{POSTGRES_CONFIG['database']}"
)

engine = create_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
metadata = MetaData()

# Users table
users_table = Table(
    'users', metadata,
    Column('id', Integer, primary_key=True, autoincrement=True),
    Column('username', String(100)),
    Column('email', String(100), unique=True),
    Column('password', String(100))
)

metadata.create_all(engine)


# --- CRUD Functions ---
def create_user(user_data: dict):
    with SessionLocal() as session:
        result = session.execute(users_table.insert().values(**user_data))
        session.commit()
        return result.inserted_primary_key[0]


def get_user(user_id: int):
    with SessionLocal() as session:
        user = session.execute(
            users_table.select().where(users_table.c.id == user_id)
        ).mappings().first()  # important to convert Row -> dict
        return dict(user) if user else None


def update_user(user_id: int, update_data: dict):
    with SessionLocal() as session:
        session.execute(
            users_table.update().where(users_table.c.id == user_id).values(**update_data)
        )
        session.commit()


def delete_user(user_id: int):
    with SessionLocal() as session:
        session.execute(users_table.delete().where(users_table.c.id == user_id))
        session.commit()