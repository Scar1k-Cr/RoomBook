from dataclasses import dataclass


@dataclass
class Room:
    room_id: int
    name: str
    square: float
    room_type: int
