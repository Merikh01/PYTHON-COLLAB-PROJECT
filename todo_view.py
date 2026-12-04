"""Module for viewing tasks in the To-Do List."""


def view_tasks(tasks: list[dict[str, object]]) -> None:
    """Display all tasks with their index and completion status."""
    if not tasks:
        print("No tasks available.")
        return

    print("Your tasks:")
    for number, task in enumerate(tasks, start=1):
        status = "x" if task["completed"] else " "
        print(f"  {number}. [{status}] {task['title']}")


if __name__ == "__main__":
    sample_tasks: list[dict[str, object]] = [
        {"title": "Learn Git", "completed": False},
        {"title": "Build To-Do App", "completed": True},
    ]
    view_tasks(sample_tasks)