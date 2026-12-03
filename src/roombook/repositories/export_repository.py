
class ExportRepository:

    def __init__(self, connection):
        self.connection = connection

    # Безопасное оформление названий таблиц и колонок
    @staticmethod
    def quote_identifier(name):
        return '"' + name.replace('"', '""') + '"'

    # Получение данных из базы данных
    def get_data_from_database(self, table_name: str) -> list:

        cursor = self.connection.cursor()

        # Проверяем существование таблицы
        cursor.execute(
            """
            SELECT name
            FROM sqlite_master
            WHERE type = 'table' AND name = ?
            AND name NOT LIKE 'sqlite_%'
            """,
            (table_name,)
        )

        if cursor.fetchone() is None:
            raise ValueError(
                f"Таблица {table_name} не найдена"
            )

        # Узнаём все внешние ключи таблицы
        cursor.execute(
            f"PRAGMA foreign_key_list({self.quote_identifier(table_name)})"
        )

        foreign_keys = cursor.fetchall()

        # Получаем все записи таблицы
        cursor.execute(
            f"SELECT * FROM {self.quote_identifier(table_name)}"
        )

        table_rows = cursor.fetchall()

        result = []

        for row in table_rows:

            # Исключаем хеш пароля
            item = {
                key: value
                for key, value in dict(row).items()
                if key != "password_hash"
            }

            for foreign_key in foreign_keys:

                column_name = foreign_key["from"]
                other_table = foreign_key["table"]
                other_column = foreign_key["to"]

                # Получаем ID связанной записи
                related_id = item.pop(column_name, None)

                # Создаём название нового ключа
                if column_name.endswith("_id"):
                    new_key = column_name[:-3]
                else:
                    new_key = other_table

                # Получаем связанную запись
                if related_id is not None:

                    cursor.execute(
                        f"""
                        SELECT *
                        FROM {self.quote_identifier(other_table)}
                        WHERE {self.quote_identifier(other_column)} = ?
                        """,
                        (related_id,)
                    )

                    related_row = cursor.fetchone()

                    if related_row is not None:

                        # Исключаем хеш пароля из связанной записи
                        item[new_key] = {
                            key: value
                            for key, value in dict(related_row).items()
                            if key != "password_hash"
                        }

                    else:
                        item[new_key] = None

                else:
                    item[new_key] = None

            result.append(item)

        return result
