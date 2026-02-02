from app.domain.models.user import User
from app.domain.ports.user_repository import UserRepository

class UserService:

    def __init__(self, repository: UserRepository):
        self.repository = repository

    def create_user(self, id: int, name: str, email: str) -> User:
        user = User(id=id, name=name, email=email)
        return self.repository.create(user)

    def list_users(self):
        return self.repository.get_all()

