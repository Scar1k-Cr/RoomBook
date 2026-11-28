class RoomService:

    def __init__(self, room_repository):
        self.room_repository = room_repository

    def get_all_rooms(self):
        return self.room_repository.get_all()

    def get_room(self, room_id):
        room = self.room_repository.get_by_id(room_id)

        if room is None:
            raise ValueError("Помещение не найдено")

        return room

    def create_room(self, room):
        if not room.name:
            raise ValueError("Название помещения не задано")

        if room.square <= 0:
            raise ValueError("Площадь должна быть положительной")

        return self.room_repository.create(room)

    def update_room(self, room):
        if room.square <= 0:
            raise ValueError("Площадь должна быть положительной")

        if not self.room_repository.get_by_id(room.room_id):
            raise ValueError("Помещение не найдено")

        return self.room_repository.update(room)

    def delete_room(self, room_id):
        if not self.room_repository.get_by_id(room_id):
            raise ValueError("Помещение не найдено")

        return self.room_repository.delete(room_id)