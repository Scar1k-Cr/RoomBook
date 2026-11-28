from dataclasses import dataclass


@dataclass
class Form:
    form_id: int
    room_type_id: int
    user_id: int
    datastart: str
    dataend: str
    status: str