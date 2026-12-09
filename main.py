"""Main entry point for the collaborative To-Do List CLI application."""

from typing import Callable

from todo_add import add_task
from todo_complete import complete_task
from todo_delete import delete_task
from todo_view import view_tasks


def print_menu() -> None:
    """Display the main menu options for the To-Do List CLI.

    Examples:
        >>> print_menu()
        <BLANKLINE>
        === To-Do List Menu ===
        1. View tasks
        2. Add task
        3. Complete task
        4. Delete task
        5. Exit
    """
    print("\n=== To-Do List Menu ===")
    print("1. View tasks")
    print("2. Add task")
    print("3. Complete task")
    print("4. Delete task")
    print("5. Exit")


def run_app(input_func: Callable[[str], str] = input) -> None:
    """Run the interactive To-Do List command loop until the user exits.

    Args:
        input_func: Callable used to read menu choices; defaults to ``input``.

    Examples:
        >>> run_app(input_func=lambda _: "5")
        <BLANKLINE>
        === To-Do List Menu ===
        1. View tasks
        2. Add task
        3. Complete task
        4. Delete task
        5. Exit
        Exiting To-Do List. Goodbye!
    """
    tasks: list[dict[str, object]] = []

    while True:
        print_menu()
        choice = input_func("Choose an option (1-5): ").strip()

        if choice == "1":
            view_tasks(tasks)

        elif choice == "2":
            add_task(tasks)

        elif choice == "3":
            if tasks:
                view_tasks(tasks)
            complete_task(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "5":
            print("Exiting To-Do List. Goodbye!")
            break

        else:
            print("Invalid option. Please choose a number from 1 to 5.")


if __name__ == "__main__":
    run_app()