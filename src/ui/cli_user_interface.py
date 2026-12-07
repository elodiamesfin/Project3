"""Contains definition for CliUserInterface class."""

from application.expense_tracker import ExpenseTracker


class CliUserInterface:
    """Defines CliUserInterface Class."""

    def __init__(self):
        self._expense_tracker = ExpenseTracker()


    def run(self) -> None:
        """Runs the Expense Tracker application."""
        while True:
            self.display_menu()
            choice = input("Enter your choice: ")

            if choice == "1":
                self.create_expense_file()

            elif choice == "2":
                self.open_expense_file()

            elif choice == "3":
                self.enter_expense()

            elif choice == "4":
                self.print_expenses()

            elif choice == "5":
                self.export_expenses()

            elif choice == "6":
                print("Exiting Expense Tracker.")
                break

            elif choice == "7":
                self.filter_by_category()

            elif choice == "8":
                self.filter_by_date_range()

            elif choice == "9":
                self.filter_by_date_and_category()


    def display_menu(self) -> None:
        print("\nExpense Tracker")
        print("1. Create Expense File")
        print("2. Open Expense File")
        print("3. Enter Expense")
        print("4. Print Expenses")
        print("5. Export Expenses")
        print("6. Exit")
        print("7. Filter Expenses by Category")
        print("8. Filter Expenses by Date Range")
        print("9. Filter Expenses by Date and Category")


    def create_expense_file(self) -> None:
        filename = input("Enter expense filename: ")
        self._expense_tracker.create_expense_file(filename)


    def enter_expense(self) -> None:
        expense = {}
        expense["date"] = input("Enter expense date (YYYY-MM-DD): ")
        expense["category"] = input("Enter expense category: ")
        expense["amount"] = float(input("Enter expense amount: "))

        print("\nSave Expense To:")
        print("1. File")
        print("2. Database")
        print("3. Both File and Database")

        storage = input("Enter storage choice: ")
        self._expense_tracker.save_expense(expense, storage)


    def open_expense_file(self) -> None:
        filename = input("Enter expense filename: ")
        self._expense_tracker.open_expense_file(filename)


    def print_expenses(self) -> None:
        print("\nPrint Expenses From:")
        print("1. File")
        print("2. Database")

        source = input("Enter source choice: ")
        self._expense_tracker.print_expenses(source)


    def filter_by_category(self) -> None:
        category = input("Enter expense category to filter: ")

        print("\nFilter Expenses From:")
        print("1. File")
        print("2. Database")

        source = input("Enter source choice: ")
        self._expense_tracker.filter_by_category(category, source)


    def filter_by_date_range(self) -> None:
        start_date = input("Enter start date (YYYY-MM-DD): ")
        end_date = input("Enter end date (YYYY-MM-DD): ")

        print("\nFilter Expenses From:")
        print("1. File")
        print("2. Database")

        source = input("Enter source choice: ")
        self._expense_tracker.filter_by_date_range(
            start_date, end_date, source
        )


    def export_expenses(self) -> None:
        filename = input("Enter CSV filename: ")

        print("\nExport Expenses From:")
        print("1. File")
        print("2. Database")

        source = input("Enter source choice: ")
        self._expense_tracker.export_expenses(filename, source)


    def filter_by_date_and_category(self) -> None:
        start_date = input("Enter start date (YYYY-MM-DD): ")
        end_date = input("Enter end date (YYYY-MM-DD): ")
        category = input("Enter expense category: ")

        print("\nFilter Expenses From:")
        print("1. File")
        print("2. Database")

        source = input("Enter source choice: ")
        self._expense_tracker.filter_by_date_and_category(
            start_date, end_date, category, source
        )