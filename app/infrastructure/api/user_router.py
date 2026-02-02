from fastapi import APIRouter
from app.application.services.user_service import UserService
from app.infrastructure.repositories.user_repo_memory import UserRepositoryMemory

router = APIRouter()
service = UserService(UserRepositoryMemory())

@router.post("/users")
def create_user(id: int, name: str, email: str):
    return service.create_user(id, name, email)

@router.get("/users")
def list_users():
    return {"message": "Lista de usuarios"}
