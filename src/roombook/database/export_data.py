
import json
import csv
import xml.etree.ElementTree as ET
import yaml
import sqlite3
import os

from .database import DB_PATH


# Подключение к базе данных RoomBook
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")

    return conn


# Безопасное оформление названий таблиц и колонок
def quote_identifier(name):
    return '"' + name.replace('"', '""') + '"'


# Получение данных из базы данных
def get_data_from_database(table_name: str) -> list:

    conn = get_connection()
    cursor = conn.cursor()

    try:
        # Проверяем, существует ли выбранная таблица
        cursor.execute(
            """
            SELECT name
            FROM sqlite_master
            WHERE type = 'table' AND name = ?
            """,
            (table_name,)
        )

        if cursor.fetchone() is None:
            raise ValueError(
                f"Таблица {table_name} не найдена"
            )

        # Узнаём все внешние ключи выбранной таблицы
        cursor.execute(
            f"PRAGMA foreign_key_list({quote_identifier(table_name)})"
        )

        foreign_keys = cursor.fetchall()

        # Получаем все строки выбранной таблицы
        cursor.execute(
            f"SELECT * FROM {quote_identifier(table_name)}"
        )

        table_rows = cursor.fetchall()

        result = []

        for row in table_rows:

            # Исключаем хеш пароля из основной записи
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
                related_id = item.pop(column_name)

                # Создаём название нового ключа
                if column_name.endswith("_id"):
                    new_key = column_name[:-3]
                else:
                    new_key = other_table

                # Ищем связанную запись
                if related_id is not None:

                    cursor.execute(
                        f"""
                        SELECT *
                        FROM {quote_identifier(other_table)}
                        WHERE {quote_identifier(other_column)} = ?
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

    finally:
        conn.close()


# Сохранение данных в JSON
def save_to_json(data: list, out_dir: str = "out"):

    os.makedirs(out_dir, exist_ok=True)

    file_path = os.path.join(out_dir, "data.json")

    with open(file_path, "w", encoding="utf-8") as file:

        json.dump(
            data,
            file,
            ensure_ascii=False,
            indent=4
        )


# Сохранение данных в YAML
def save_to_yaml(data: list, out_dir: str = "out"):

    os.makedirs(out_dir, exist_ok=True)

    file_path = os.path.join(out_dir, "data.yaml")

    with open(file_path, "w", encoding="utf-8") as file:

        yaml.safe_dump(
            data,
            file,
            allow_unicode=True,
            sort_keys=False
        )


# Создание XML-тегов
def build_xml_tags(parent_tag, data_dict):

    for key, value in data_dict.items():

        child_tag = ET.SubElement(
            parent_tag,
            str(key)
        )

        if isinstance(value, dict):

            build_xml_tags(child_tag, value)

        else:

            if value is None:
                child_tag.text = ""
            else:
                child_tag.text = str(value)


# Сохранение данных в XML
def save_to_xml(data: list, out_dir: str = "out"):

    os.makedirs(out_dir, exist_ok=True)

    file_path = os.path.join(out_dir, "data.xml")

    root = ET.Element("records")

    for record in data:

        record_tag = ET.SubElement(
            root,
            "record"
        )

        build_xml_tags(record_tag, record)

    tree = ET.ElementTree(root)

    ET.indent(tree, space="    ")

    tree.write(
        file_path,
        encoding="utf-8",
        xml_declaration=True
    )


# Преобразование вложенной записи в строку CSV
def to_csv_row(record: dict) -> dict:

    row = {}

    for key, value in record.items():

        if isinstance(value, dict):

            for sub_key, sub_value in value.items():

                new_column_name = f"{key}_{sub_key}"

                row[new_column_name] = sub_value

        else:

            row[key] = value

    return row


# Сохранение данных в CSV
def save_to_csv(data: list, out_dir: str = "out"):

    os.makedirs(out_dir, exist_ok=True)

    file_path = os.path.join(out_dir, "data.csv")

    csv_rows = []

    for record in data:

        csv_rows.append(
            to_csv_row(record)
        )

    # Формируем заголовки таблицы
    headers = []

    for row in csv_rows:

        for key in row.keys():

            if key not in headers:
                headers.append(key)

    with open(
        file_path,
        "w",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=headers,
            delimiter=";"
        )

        writer.writeheader()
        writer.writerows(csv_rows)


# Экспорт данных во все форматы
def export_all_formats(table_name: str, out_dir: str = "out"):

    data = get_data_from_database(table_name)

    save_to_json(data, out_dir)
    save_to_yaml(data, out_dir)
    save_to_xml(data, out_dir)
    save_to_csv(data, out_dir)


# Запуск экспорта
if __name__ == "__main__":

    print("\n===== RoomBook: Экспорт данных =====")

    print("\nДоступные таблицы:")

    print("1. user_roles")
    print("2. room_types")
    print("3. users")
    print("4. rooms")
    print("5. forms")
    print("6. reservations")

    table_name = input("\nВведите название таблицы: ")

    try:

        export_all_formats(table_name)

        print("\nЭкспорт успешно завершён!")
        print("\nФайлы находятся в папке out.")

    except (ValueError, sqlite3.Error) as e:

        print(f"\nОшибка экспорта: {e}")
