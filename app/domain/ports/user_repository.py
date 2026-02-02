from abc import ABC, abstractmethod
from app.domain.models.user import User

class UserRepository(ABC):

    @abstractmethod
    def create(self, user: User) -> User:
        pass

    @abstractmethod
    def get_all(self) -> list[User]:
        pass


