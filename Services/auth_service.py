from Repositories.user_repost import UserRepository
from Models.user import User

class AuthService:

    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository
        self._current_user = None

    @property
    def current_user(self):
        return self._current_user

    @property
    def is_authenticated(self):
        return self._current_user is not None

    def login(self, username, password):
        if self.user_repository.get_by_username(username) is None: raise ValueError("User not found")
        if self.user_repository.verify_password(username, password):
            self._current_user = self.user_repository.get_by_username(username)
            print("successfully logged in")

    def logout(self):
        if self.is_authenticated() is not None:
            self._current_user = None

    def register_user(self, user: User):
        self.user_repository.add(user)
