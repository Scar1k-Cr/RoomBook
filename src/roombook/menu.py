from .models.room import Room
from .models.form import Form
from .models.reservation import Reservation


# -------------------------
# EMPLOYEE MENU
# -------------------------
def employee_menu(
    user,
    room_service,
    form_service,
    reservation_service
):

    while True:

        print(f"\n===== Сотрудник ({user.name}) =====")
        print("1. Меню помещений")
        print("2. Меню заявок")
        print("3. Меню бронирований")
        print("0. Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            rooms_menu(room_service)

        elif choice == "2":
            forms_menu(form_service)

        elif choice == "3":
            reservations_menu(reservation_service)

        elif choice == "0":
            break

        else:
            print("Неверный выбор")


# -------------------------
# CLIENT MENU
# -------------------------
def client_menu(
    user,
    room_service,
    form_service,
    reservation_service
):

    while True:

        print(f"\n===== Клиент ({user.name}) =====")
        print("1. Просмотреть помещения")
        print("2. Мои заявки")
        print("3. Создать заявку")
        print("4. Мои бронирования")
        print("0. Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            show_rooms(room_service)

        elif choice == "2":
            show_user_forms(form_service, user.user_id)

        elif choice == "3":
            create_form_ui(form_service, user.user_id)

        elif choice == "4":
            show_user_reservations(
                reservation_service,
                user.user_id
            )

        elif choice == "0":
            break

        else:
            print("Неверный выбор")


# -------------------------
# ROOMS
# -------------------------
def rooms_menu(room_service):

    while True:

        print("\n===== Помещения =====")
        print("1. Добавить")
        print("2. Показать")
        print("3. Удалить")
        print("0. Назад")

        choice = input("Выберите действие: ")

        if choice == "1":

            name = input("Название помещения: ")

            try:
                square = float(input("Площадь: "))
                room_type = int(input("ID типа помещения: "))

                room = Room(
                    room_id=0,
                    name=name,
                    square=square,
                    room_type=room_type
                )

                room_service.create_room(room)
                print("Помещение добавлено")

            except Exception as e:
                print(f"Ошибка: {e}")

        elif choice == "2":
            show_rooms(room_service)

        elif choice == "3":

            try:
                room_id = int(input("ID помещения: "))
                room_service.delete_room(room_id)

                print("Помещение удалено")

            except Exception as e:
                print(f"Ошибка: {e}")

        elif choice == "0":
            break

        else:
            print("Неверный выбор")


def show_rooms(room_service):

    rooms = room_service.get_all_rooms()

    if not rooms:
        print("\nПомещений нет")
        return

    print("\n===== Список помещений =====")

    for room in rooms:
        print(
            f"{room.room_id} | "
            f"{room.name} | "
            f"{room.square} м² | "
            f"Тип: {room.room_type}"
        )


# -------------------------
# FORMS
# -------------------------
def forms_menu(form_service):

    while True:

        print("\n===== Заявки =====")
        print("1. Все заявки")
        print("2. Изменить статус заявки")
        print("0. Назад")

        choice = input("Выберите действие: ")

        if choice == "1":

            forms = form_service.get_forms()

            if not forms:
                print("Заявок нет")
                continue

            for form in forms:
                print(
                    f"{form.form_id} | "
                    f"User: {form.user_id} | "
                    f"Тип помещения: {form.room_type_id} | "
                    f"{form.datastart} - {form.dataend} | "
                    f"Статус: {form.status}"
                )

        elif choice == "2":

            try:
                form_id = int(input("ID заявки: "))

                print("1. pending")
                print("2. accepted")
                print("3. rejected")

                status_choice = input("Выберите статус: ")

                statuses = {
                    "1": "pending",
                    "2": "accepted",
                    "3": "rejected"
                }

                if status_choice not in statuses:
                    print("Неверный статус")
                    continue

                form_service.change_status(
                    form_id,
                    statuses[status_choice]
                )

                print("Статус изменён")

            except Exception as e:
                print(f"Ошибка: {e}")

        elif choice == "0":
            break

        else:
            print("Неверный выбор")


def show_user_forms(form_service, user_id):

    forms = form_service.get_user_forms(user_id)

    if not forms:
        print("\nУ вас нет заявок")
        return

    print("\n===== Мои заявки =====")

    for form in forms:
        print(
            f"{form.form_id} | "
            f"Тип помещения: {form.room_type_id} | "
            f"{form.datastart} - {form.dataend} | "
            f"Статус: {form.status}"
        )


def create_form_ui(form_service, user_id):

    print("\n===== Создание заявки =====")

    try:
        room_type_id = int(input("ID типа помещения: "))
        datastart = input("Дата и время начала (YYYY-MM-DD HH:MM): ")
        dataend = input("Дата и время окончания (YYYY-MM-DD HH:MM): ")

        form = Form(
            form_id=0,
            room_type_id=room_type_id,
            user_id=user_id,
            datastart=datastart,
            dataend=dataend,
            status="pending"
        )

        form_service.create_form(form)

        print("Заявка отправлена")

    except Exception as e:
        print(f"Ошибка: {e}")


# -------------------------
# RESERVATIONS
# -------------------------
def reservations_menu(reservation_service):

    while True:

        print("\n===== Бронирования =====")
        print("1. Все бронирования")
        print("0. Назад")

        choice = input("Выберите действие: ")

        if choice == "1":

            reservations = reservation_service.get_all_reservations()

            if not reservations:
                print("Бронирований нет")
                continue

            for reservation in reservations:
                print(
                    f"{reservation.reservation_id} | "
                    f"Room: {reservation.room_id} | "
                    f"User: {reservation.user_id} | "
                    f"{reservation.datastart} - "
                    f"{reservation.dataend}"
                )

        elif choice == "0":
            break

        else:
            print("Неверный выбор")


def show_user_reservations(reservation_service, user_id):

    reservations = reservation_service.get_user_reservations(user_id)

    if not reservations:
        print("\nУ вас нет бронирований")
        return

    print("\n===== Мои бронирования =====")

    for reservation in reservations:
        print(
            f"{reservation.reservation_id} | "
            f"Room: {reservation.room_id} | "
            f"{reservation.datastart} - "
            f"{reservation.dataend}"
        )
