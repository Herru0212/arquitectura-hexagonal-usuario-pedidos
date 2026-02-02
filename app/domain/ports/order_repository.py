from abc import ABC, abstractmethod
from app.domain.models.order import Order

class OrderRepository(ABC):

    @abstractmethod
    def create(self, order: Order) -> Order:
        pass

    @abstractmethod
    def get_by_user(self, user_id: int) -> list[Order]:
        pass

