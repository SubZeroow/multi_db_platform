from fastapi import APIRouter
from app.services.user_service import create_user

router = APIRouter()

@router.post("/users")
def add_user(name: str, email: str):
    return create_user(name, email)
