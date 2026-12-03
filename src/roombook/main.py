
from src.roombook.database.database import init_db, get_connection
from src.roombook.auth import login, register
from src.roombook.menu import employee_menu, client_menu

from src.roombook.repositories.user_repository import UserRepository
from src.roombook.repositories.room_repository import RoomRepository
from src.roombook.repositories.room_type_repository import RoomTypeRepository
from src.roombook.repositories.form_repository import FormRepository
from src.roombook.repositories.reservation_repository import ReservationRepository

from src.roombook.services.auth_service import AuthService
from src.roombook.services.room_service import RoomService
from src.roombook.services.form_service import FormService
from src.roombook.services.reservation_service import ReservationService


def main():
    # Инициализация базы данных
    init_db()

    # Подключение к базе данных
    connection = get_connection()

    try:
        # Создание репозиториев
        user_repository = UserRepository(connection)
        room_repository = RoomRepository(connection)
        room_type_repository = RoomTypeRepository(connection)
        form_repository = FormRepository(connection)
        reservation_repository = ReservationRepository(connection)

        # Создание сервисов
        auth_service = AuthService(user_repository)

        room_service = RoomService(room_repository)

        form_service = FormService(
            form_repository,
            user_repository,
            room_type_repository,
            room_repository,
            reservation_repository
        )

        reservation_service = ReservationService(
            reservation_repository,
            room_repository,
            user_repository
        )

        # Главное меню
        while True:
            print("\n===== RoomBook =====")
            print("1. Вход")
            print("2. Регистрация")
            print("0. Выход")

            choice = input("Выберите действие: ")

            if choice == "1":
                user = login(auth_service)

                if not user:
                    continue

                if user.user_role == 2:
                    employee_menu(
                        user,
                        room_service,
                        form_service,
                        reservation_service
                    )
                else:
                    client_menu(
                        user,
                        room_service,
                        form_service,
                        reservation_service
                    )

            elif choice == "2":
                register(auth_service)

            elif choice == "0":
                print("\nДо свидания!")
                break

            else:
                print("\nНеверный выбор")

    finally:
        # Закрытие соединения с базой данных
        connection.close()


if __name__ == "__main__":
    main()
