from dataclasses import fields


class BaseRepository:

    def __init__(self, connection, model, table, id_column):
        self.connection = connection
        self.model = model
        self.table = table
        self.id_column = id_column

    def create(self, obj):
        columns = [
            field.name for field in fields(obj)
            if field.name != self.id_column
        ]

        values = [getattr(obj, column) for column in columns]

        sql = f"""
            INSERT INTO {self.table}
            ({', '.join(columns)})
            VALUES ({', '.join(['?'] * len(columns))})
        """

        cursor = self.connection.execute(sql, values)
        self.connection.commit()

        return cursor.lastrowid

    def get_by_id(self, object_id):
        cursor = self.connection.execute(
            f"SELECT * FROM {self.table} WHERE {self.id_column} = ?",
            (object_id,)
        )

        row = cursor.fetchone()

        if row is None:
            return None

        return self.model(**dict(row))

    def get_all(self):
        cursor = self.connection.execute(
            f"SELECT * FROM {self.table}"
        )

        return [
            self.model(**dict(row))
            for row in cursor.fetchall()
        ]

    def update(self, obj):
        columns = [
            field.name for field in fields(obj)
            if field.name != self.id_column
        ]

        values = [getattr(obj, column) for column in columns]
        values.append(getattr(obj, self.id_column))

        sql = f"""
            UPDATE {self.table}
            SET {', '.join(column + ' = ?' for column in columns)}
            WHERE {self.id_column} = ?
        """

        cursor = self.connection.execute(sql, values)
        self.connection.commit()

        return cursor.rowcount > 0

    def delete(self, object_id):
        cursor = self.connection.execute(
            f"DELETE FROM {self.table} WHERE {self.id_column} = ?",
            (object_id,)
        )

        self.connection.commit()

        return cursor.rowcount > 0