from .base_repository import BaseRepository
from ..models.room_type import RoomType


class RoomTypeRepository(BaseRepository):

    def __init__(self, connection):
        super().__init__(
            connection,
            RoomType,
            "room_types",
            "room_type_id"
        )