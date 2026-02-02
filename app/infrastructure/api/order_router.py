from fastapi import APIRouter
from app.application.services.order_service import OrderService
from app.infrastructure.repositories.order_repo_memory import OrderRepositoryMemory

router = APIRouter()
service = OrderService(OrderRepositoryMemory())

@router.post("/orders")
def create_order(id: int, user_id: int, description: str):
    return service.create_order(id, user_id, description)

@router.get("/orders")
def list_orders():
    return {"message": "Lista de pedidos"}

