"""Module for deleting tasks from the To-Do List."""


def delete_task(tasks: list[dict[str, object]]) -> None:
    """Show the tasks, ask which one to delete, confirm, and remove it."""
    if not tasks:
        print("No tasks available to delete.")
        return

    print("Your tasks:")
    for number, task in enumerate(tasks, start=1):
        status = "x" if task["completed"] else " "
        print(f"  {number}. [{status}] {task['title']}")

    while True:
        choice = input("Enter task number to delete (or 'q' to cancel): ").strip()

        if choice.lower() == "q":
            print("Delete cancelled.")
            return

        if not choice.isdecimal():
            print("Invalid input. Please enter a valid number.")
            continue

        index = int(choice) - 1
        if not 0 <= index < len(tasks):
            print("Task number out of range. Please try again.")
            continue

        title = tasks[index]["title"]
        confirm = input(f"Delete '{title}'? (y/n): ").strip().lower()
        if confirm == "y":
            tasks.pop(index)
            print(f"Task '{title}' deleted successfully.")
        else:
            print("Delete cancelled.")
        return


if __name__ == "__main__":
    sample_tasks: list[dict[str, object]] = [
        {"title": "Learn Git", "completed": False},
        {"title": "Build To-Do App", "completed": True},
    ]
    delete_task(sample_tasks)
    print("Remaining tasks:", sample_tasks)