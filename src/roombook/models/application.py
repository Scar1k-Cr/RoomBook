from dataclasses import dataclass


@dataclass
class Application:
    application_id: int
    user_id: int
    room_id: int
    application_status_id: int
    date: str