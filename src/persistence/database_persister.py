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

    def print_expenses(self)->None:
        connection = self.connect()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT expenses.expense_date, categories.category_name, "
            "expenses.amount FROM expenses "
            "JOIN categories ON expenses.category_id = categories.category_id"
        )

        for row in cursor.fetchall():
            expense = {}
            expense["date"] = str(row[0])
            expense["category"] = row[1]
            expense["amount"] = float(row[2])
            print(expense)

        cursor.close()
        connection.close()

    def filter_by_category(self, category:str)->None:
        connection = self.connect()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT expenses.expense_date, categories.category_name, "
            "expenses.amount FROM expenses "
            "JOIN categories ON expenses.category_id = categories.category_id"
        )

        for row in cursor.fetchall():
            expense = {}
            expense["date"] = str(row[0])
            expense["category"] = row[1]
            expense["amount"] = float(row[2])

            if expense["category"] == category:
                print(expense)

        cursor.close()
        connection.close()

    def filter_by_date_range(self, start_date:str, end_date:str)->None:
        connection = self.connect()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT expenses.expense_date, categories.category_name, "
            "expenses.amount FROM expenses "
            "JOIN categories ON expenses.category_id = categories.category_id"
        )

        for row in cursor.fetchall():
            expense = {}
            expense["date"] = str(row[0])
            expense["category"] = row[1]
            expense["amount"] = float(row[2])

            if start_date <= expense["date"] <= end_date:
                print(expense)

        cursor.close()
        connection.close()