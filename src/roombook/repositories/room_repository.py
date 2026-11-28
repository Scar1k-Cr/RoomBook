
from .base_repository import BaseRepository
from ..models.room import Room


class RoomRepository(BaseRepository):

    def __init__(self, connection):
        super().__init__(
            connection,
            Room,
            "rooms",
            "room_id"
        )

    def get_available_by_type(self, room_type_id, datastart, dataend):
        cursor = self.connection.execute(
            """
            SELECT *
            FROM rooms AS r
            WHERE r.room_type = ?
            AND NOT EXISTS (
                SELECT 1
                FROM reservations AS res
                WHERE res.room_id = r.room_id
                AND res.datastart < ?
                AND res.dataend > ?
            )
            ORDER BY r.room_id
            LIMIT 1
            """,
            (room_type_id, dataend, datastart)
        )

        row = cursor.fetchone()

        if row is None:
            return None

        return Room(**dict(row))
