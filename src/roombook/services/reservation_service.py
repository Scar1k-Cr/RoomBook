class ReservationService:

    def __init__(
        self,
        reservation_repository,
        room_repository,
        user_repository
    ):
        self.reservation_repository = reservation_repository
        self.room_repository = room_repository
        self.user_repository = user_repository

    def create_reservation(self, reservation):

        if not self.room_repository.get_by_id(
            reservation.room_id
        ):
            raise ValueError("Помещение не найдено")

        if not self.user_repository.get_by_id(
            reservation.user_id
        ):
            raise ValueError("Пользователь не найден")

        if reservation.dataend <= reservation.datastart:
            raise ValueError("Некорректный период бронирования")

        return self.reservation_repository.create(reservation)

    def get_all_reservations(self):
        return self.reservation_repository.get_all()

    def get_user_reservations(self, user_id):

        if not self.user_repository.get_by_id(user_id):
            raise ValueError("Пользователь не найден")

        return self.reservation_repository.get_by_user(user_id)

    def delete_reservation(self, reservation_id):

        if not self.reservation_repository.get_by_id(
            reservation_id
        ):
            raise ValueError("Бронирование не найдено")

        return self.reservation_repository.delete(reservation_id)