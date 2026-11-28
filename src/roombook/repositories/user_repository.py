from .base_repository import BaseRepository
from ..models.user import User


class UserRepository(BaseRepository):

    def __init__(self, connection):
        super().__init__(
            connection,
            User,
            "users",
            "user_id"
        )

    def get_by_name(self, name):
        cursor = self.connection.execute(
            "SELECT * FROM users WHERE name = ?",
            (name,)
        )

        row = cursor.fetchone()

        if row is None:
            return None

        return User(**dict(row))