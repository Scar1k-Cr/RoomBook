
from .base_repository import BaseRepository
from ..models.form import Form


class FormRepository(BaseRepository):

    def __init__(self, connection):
        super().__init__(
            connection,
            Form,
            "forms",
            "form_id"
        )

    def get_by_user(self, user_id):
        cursor = self.connection.execute(
            "SELECT * FROM forms WHERE user_id = ?",
            (user_id,)
        )

        return [
            Form(**dict(row))
            for row in cursor.fetchall()
        ]

