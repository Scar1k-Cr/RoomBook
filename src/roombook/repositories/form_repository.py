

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

    # Получение заявок конкретного пользователя
    def get_by_user(self, user_id):

        cursor = self.connection.execute(
            "SELECT * FROM forms WHERE user_id = ?",
            (user_id,)
        )

        return [
            Form(**dict(row))
            for row in cursor.fetchall()
        ]

    # Изменение статуса заявки
    def update_status(self, form_id, status):

        cursor = self.connection.execute(
            """
            UPDATE forms
            SET status = ?
            WHERE form_id = ?
            """,
            (status, form_id)
        )

        return cursor.rowcount > 0


