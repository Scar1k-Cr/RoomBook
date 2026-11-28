
class FormService:

    def __init__(
        self,
        form_repository,
        user_repository,
        room_type_repository,
        room_repository,
        reservation_repository
    ):
        self.form_repository = form_repository
        self.user_repository = user_repository
        self.room_type_repository = room_type_repository
        self.room_repository = room_repository
        self.reservation_repository = reservation_repository

    def create_form(self, form):

        if not self.user_repository.get_by_id(form.user_id):
            raise ValueError("Пользователь не найден")

        if not self.room_type_repository.get_by_id(
            form.room_type_id
        ):
            raise ValueError("Тип помещения не найден")

        if form.dataend <= form.datastart:
            raise ValueError("Некорректный период заявки")

        form.status = "pending"

        return self.form_repository.create(form)

    def get_forms(self):
        return self.form_repository.get_all()

    def get_user_forms(self, user_id):

        if not self.user_repository.get_by_id(user_id):
            raise ValueError("Пользователь не найден")

        return self.form_repository.get_by_user(user_id)

    def change_status(self, form_id, status):

        allowed_statuses = [
            "pending",
            "accepted",
            "rejected"
        ]

        if status not in allowed_statuses:
            raise ValueError("Недопустимый статус")

        form = self.form_repository.get_by_id(form_id)

        if form is None:
            raise ValueError("Заявка не найдена")

        connection = self.form_repository.connection

        if status == "accepted":

            with connection:

                exists = self.reservation_repository.exists_for_form(
                    form
                )

                if not exists:

                    room = self.room_repository.get_available_by_type(
                        form.room_type_id,
                        form.datastart,
                        form.dataend
                    )

                    if room is None:
                        raise ValueError(
                            "Нет свободных помещений данного типа "
                            "на выбранное время"
                        )

                    connection.execute(
                        """
                        INSERT INTO reservations
                        (room_id, user_id, datastart, dataend)
                        VALUES (?, ?, ?, ?)
                        """,
                        (
                            room.room_id,
                            form.user_id,
                            form.datastart,
                            form.dataend
                        )
                    )

                connection.execute(
                    """
                    UPDATE forms
                    SET status = ?
                    WHERE form_id = ?
                    """,
                    (status, form_id)
                )

            form.status = status
            return form

        form.status = status

        return self.form_repository.update(form)
