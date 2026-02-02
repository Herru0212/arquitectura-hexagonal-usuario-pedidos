from app.domain.ports.order_repository import OrderRepository
from app.domain.models.order import Order

class OrderRepositoryMemory(OrderRepository):

    def __init__(self):
        self.orders = []

    def create(self, order: Order) -> Order:
        self.orders.append(order)
        return order

    def get_by_user(self, user_id: int):
        return [o for o in self.orders if o.user_id == user_id]


