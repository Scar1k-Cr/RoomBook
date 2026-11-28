from repositories.base_repository import BaseRepository
from models.user_role import UserRole


class UserRoleRepository(BaseRepository):

    def __init__(self, connection):
        super().__init__(
            connection,
            UserRole,
            "user_roles",
            "user_role_id"
        )