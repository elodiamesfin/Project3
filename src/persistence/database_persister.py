"""Contains definition for DatabasePersister class."""

import yaml
import mysql.connector


class DatabasePersister:
    """Defines DatabasePersister Class."""

    def __init__(self):
        with open("config/database.yaml", "r") as f:
            self._config = yaml.safe_load(f)["database"]

    def connect(self):
        return mysql.connector.connect(**self._config)

    def save_expense(self, expense:dict)->None:
        connection = self.connect()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT category_id FROM categories WHERE category_name = %s",
            (expense["category"],)
        )

        category = cursor.fetchone()

        if category is None:
            cursor.execute(
                "INSERT INTO categories (category_name) VALUES (%s)",
                (expense["category"],)
            )
            category_id = cursor.lastrowid
        else:
            category_id = category[0]

        cursor.execute(
            "INSERT INTO expenses (expense_date, category_id, amount) "
            "VALUES (%s, %s, %s)",
            (expense["date"], category_id, expense["amount"])
        )

        connection.commit()
        cursor.close()
        connection.close()