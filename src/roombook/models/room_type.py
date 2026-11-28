from dataclasses import dataclass


@dataclass
class RoomType:
    room_type_id: int
    name: str
    description: str | None
