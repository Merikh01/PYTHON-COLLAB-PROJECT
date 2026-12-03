"""Module for marking tasks as completed in the To-Do List."""


def complete_task(tasks: list[dict[str, object]]) -> None:
    """Prompt the user for a task number and mark it as completed."""
    if not tasks:
        print("No tasks available to complete.")
        return

    while True:
        choice = input("Enter task number to mark as completed: ").strip()
        if not choice.isdigit():
            print("Invalid input. Please enter a valid number.")
            continue

        index = int(choice) - 1
        if 0 <= index < len(tasks):
            tasks[index]["completed"] = True
            print(f"Task '{tasks[index]['title']}' marked as completed.")
            return

        print("Task number out of range. Please try again.")


if __name__ == "__main__":
    sample_tasks: list[dict[str, object]] = [{"title": "Learn Git", "completed": False}]
    complete_task(sample_tasks)
    print("Updated tasks:", sample_tasks)
