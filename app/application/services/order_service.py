from app.domain.models.order import Order
from app.domain.ports.order_repository import OrderRepository

class OrderService:

    def __init__(self, repository: OrderRepository):
        self.repository = repository

    def create_order(self, id: int, user_id: int, description: str):
        order = Order(id=id, user_id=user_id, description=description)
        return self.repository.create(order)

    def get_orders_by_user(self, user_id: int):
        return self.repository.get_by_user(user_id)

