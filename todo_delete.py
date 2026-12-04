"""Module for deleting tasks from the To-Do List."""


def delete_task(tasks: list[dict[str, object]]) -> None:
    """Prompt the user for a task number and remove that task from the list."""
    if not tasks:
        print("No tasks available to delete.")
        return

    while True:
        choice = input("Enter task number to delete: ").strip()
        if not choice.isdigit():
            print("Invalid input. Please enter a valid number.")
            continue

        index = int(choice) - 1
        if 0 <= index < len(tasks):
            removed = tasks.pop(index)
            print(f"Task '{removed['title']}' deleted successfully.")
            return

        print("Task number out of range. Please try again.")


if __name__ == "__main__":
    sample_tasks: list[dict[str, object]] = [
        {"title": "Learn Git", "completed": False},
        {"title": "Write code", "completed": True},
    ]
    delete_task(sample_tasks)
    print("Remaining tasks:", sample_tasks)
