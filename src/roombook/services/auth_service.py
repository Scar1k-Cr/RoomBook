
import hashlib

from ..models.user import User


class AuthService:

    READER_ROLE_ID = 1

    def __init__(self, user_repository):
        self.user_repository = user_repository

    @staticmethod
    def hash_password(password):
        return hashlib.sha256(
            password.encode()
        ).hexdigest()

    def authenticate(self, name, password):
        user = self.user_repository.get_by_name(name)

        if user is None:
            return None

        password_hash = self.hash_password(password)

        if user.password_hash != password_hash:
            return None

        return user

    def register(
        self,
        name,
        surname,
        patronymic,
        password
    ):
        if not name or not surname or not password:
            raise ValueError(
                "Имя, фамилия и пароль обязательны"
            )

        if self.user_repository.get_by_name(name):
            raise ValueError(
                "Пользователь уже существует"
            )

        user = User(
            user_id=0,
            name=name,
            surname=surname,
            patronymic=patronymic,
            password_hash=self.hash_password(password),
            user_role=self.READER_ROLE_ID
        )

        return self.user_repository.create(user)
