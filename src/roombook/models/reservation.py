from dataclasses import dataclass


@dataclass
class Reservation:
    reservation_id: int
    room_id: int
    user_id: int
    datastart: str
    dataend: str