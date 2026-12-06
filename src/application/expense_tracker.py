"""Contains definition for ExpenseTracker class."""

from persistence.file_persister import FilePersister
from persistence.database_persister import DatabasePersister


class ExpenseTracker:
    """Defines ExpenseTracker Class."""

    def __init__(self):
        self._file_persister = FilePersister()

    def create_expense_file(self, filename:str)->None:
        self._file_persister.create_expense_file(filename)

    def save_expense(self, expense:dict, storage:str="1")->None:
        if storage == "1":
            self._file_persister.save_expense(expense)
        elif storage == "2":
            database_persister = DatabasePersister()
            database_persister.save_expense(expense)
        elif storage == "3":
            self._file_persister.save_expense(expense)
            database_persister = DatabasePersister()
            database_persister.save_expense(expense)
        else:
            print("Invalid storage option.")

    def open_expense_file(self, filename:str)->None:
        self._file_persister.open_expense_file(filename)

    def print_expenses(self, source:str="1")->None:
        if source == "1":
            self._file_persister.print_expenses()
        elif source == "2":
            database_persister = DatabasePersister()
            database_persister.print_expenses()
        else:
            print("Invalid source option.")

    def filter_by_category(self, category:str, source:str="1")->None:
        if source == "1":
            self._file_persister.filter_by_category(category)
        elif source == "2":
            database_persister = DatabasePersister()
            database_persister.filter_by_category(category)
        else:
            print("Invalid source option.")

    def filter_by_date_range(self, start_date:str, end_date:str, source:str="1")->None:
        if source == "1":
            self._file_persister.filter_by_date_range(start_date, end_date)
        elif source == "2":
            database_persister = DatabasePersister()
            database_persister.filter_by_date_range(start_date, end_date)
        else:
            print("Invalid source option.")

    def export_expenses(self, filename:str, source:str="1")->None:
        if source == "1":
            self._file_persister.export_expenses(filename)
        elif source == "2":
            database_persister = DatabasePersister()
            database_persister.export_expenses(filename)
        else:
            print("Invalid source option.")

    def filter_by_date_and_category(self, start_date:str, end_date:str, category:str, source:str="1")->None:
        if source == "1":
            self._file_persister.filter_by_date_and_category(start_date, end_date, category)
        elif source == "2":
            database_persister = DatabasePersister()
            database_persister.filter_by_date_and_category(start_date, end_date, category)
        else:
            print("Invalid source option.")