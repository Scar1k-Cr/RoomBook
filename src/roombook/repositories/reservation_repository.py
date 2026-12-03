
from .base_repository import BaseRepository
from ..models.reservation import Reservation


class ReservationRepository(BaseRepository):

    def __init__(self, connection):
        super().__init__(
            connection,
            Reservation,
            "reservations",
            "reservation_id"
        )

    # Получение бронирований конкретного пользователя
    def get_by_user(self, user_id):

        cursor = self.connection.execute(
            "SELECT * FROM reservations WHERE user_id = ?",
            (user_id,)
        )

        return [
            Reservation(**dict(row))
            for row in cursor.fetchall()
        ]

    # Проверка существования бронирования по заявке
    def exists_for_form(self, form):

        cursor = self.connection.execute(
            """
            SELECT 1
            FROM reservations AS res
            JOIN rooms AS r ON r.room_id = res.room_id
            WHERE res.user_id = ?
            AND r.room_type = ?
            AND res.datastart = ?
            AND res.dataend = ?
            LIMIT 1
            """,
            (
                form.user_id,
                form.room_type_id,
                form.datastart,
                form.dataend
            )
        )

        return cursor.fetchone() is not None

    # Создание бронирования на основании заявки
    def create_for_form(
        self,
        room_id,
        user_id,
        datastart,
        dataend
    ):

        cursor = self.connection.execute(
            """
            INSERT INTO reservations
            (room_id, user_id, datastart, dataend)
            VALUES (?, ?, ?, ?)
            """,
            (
                room_id,
                user_id,
                datastart,
                dataend
            )
        )

        return cursor.lastrowid
