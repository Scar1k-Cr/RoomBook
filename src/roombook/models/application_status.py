from dataclasses import dataclass


@dataclass
class ApplicationStatus:
    application_status_id: int
    name: str