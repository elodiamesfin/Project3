"""Main entry point for Expense Tracker application."""

import yaml

from ui.cli_user_interface import CliUserInterface


def main() -> None:
    """Run the Expense Tracker application."""
    with open("config/database.yaml", "r") as f:
        config = yaml.safe_load(f)["database"]

    user_interface = CliUserInterface(config)
    user_interface.run()


if __name__ == "__main__":
    main()