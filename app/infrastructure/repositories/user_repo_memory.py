from app.domain.ports.user_repository import UserRepository
from app.domain.models.user import User

class UserRepositoryMemory(UserRepository):

    def __init__(self):
        self.users = []

    def create(self, user: User) -> User:
        self.users.append(user)
        return user

    def get_all(self):
        return self.users


