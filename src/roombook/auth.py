
from src.roombook.services.auth_service import AuthService


def login(auth_service):
    print("\n=== Авторизация RoomBook ===")

    name_value = input("Имя: ")
    password_value = input("Пароль: ")

    user = auth_service.authenticate(name_value, password_value)

    if not user:
        print("\nНеверное имя или пароль")
        return None

    print(f"\nДобро пожаловать, {user.name} {user.surname}")
    return user


def register(auth_service):
    print("\n=== Регистрация пользователя ===")

    name = input("Имя: ")
    surname = input("Фамилия: ")
    patronymic = input("Отчество: ")

    if not patronymic:
        patronymic = None

    password = input("Пароль: ")

    try:
        auth_service.register(
            name,
            surname,
            patronymic,
            password
        )

        print("\nРегистрация успешна")

    except Exception as e:
        print(f"\nОшибка: {e}")
