"""Main entry point for the collaborative To-Do List CLI application."""

from todo_add import add_task
from todo_complete import complete_task
from todo_delete import delete_task
from todo_view import view_tasks


def print_menu() -> None:
    """Display the main menu options."""
    print("\n=== To-Do List Menu ===")
    print("1. View tasks")
    print("2. Add task")
    print("3. Complete task")
    print("4. Delete task")
    print("5. Exit")


def run_app() -> None:
    """Run the interactive To-Do List loop."""
    tasks: list[dict[str, object]] = []

    while True:
        print_menu()
        choice = input("Choose an option (1-5): ").strip()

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
