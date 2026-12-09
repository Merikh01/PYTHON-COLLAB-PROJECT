"""Delete tasks from the command-line To-Do List application."""

from typing import Callable


def remove_task_by_number(
    tasks: list[dict[str, object]],
    task_number: int,
) -> dict[str, object]:
    """Remove and return a task using its 1-based list number.

    Args:
        tasks: Mutable list of task dictionaries.
        task_number: One-based position of the task to remove.

    Returns:
        The removed task dictionary.

    Raises:
        IndexError: If ``task_number`` is outside ``1..len(tasks)``.

    Examples:
        >>> items = [
        ...     {"title": "Learn Git", "completed": False},
        ...     {"title": "Build To-Do App", "completed": True},
        ... ]
        >>> remove_task_by_number(items, 1)
        {'title': 'Learn Git', 'completed': False}
        >>> len(items)
        1
        >>> remove_task_by_number(items, 5)
        Traceback (most recent call last):
            ...
        IndexError: Task number out of range.
    """
    index = task_number - 1
    if not 0 <= index < len(tasks):
        raise IndexError("Task number out of range.")

    return tasks.pop(index)


def delete_task(
    tasks: list[dict[str, object]],
    input_func: Callable[[str], str] = input,
) -> None:
    """Display tasks, prompt for a selection and confirmation, and delete it.

    Args:
        tasks: Mutable list of task dictionaries to update in place.
        input_func: Callable used to read user prompts; defaults to ``input``.

    Examples:
        >>> delete_task([])
        No tasks available to delete.
        >>> items = [
        ...     {"title": "Learn Git", "completed": False},
        ...     {"title": "Build To-Do App", "completed": True},
        ... ]
        >>> responses = iter(["2", "y"])
        >>> delete_task(items, input_func=lambda _: next(responses))
        Your tasks:
          1. [ ] Learn Git
          2. [x] Build To-Do App
        Task 'Build To-Do App' deleted successfully.
        >>> items
        [{'title': 'Learn Git', 'completed': False}]
    """
    if not tasks:
        print("No tasks available to delete.")
        return

    print("Your tasks:")
    for number, task in enumerate(tasks, start=1):
        status = "x" if task["completed"] else " "
        print(f"  {number}. [{status}] {task['title']}")

    while True:
        choice = input_func(
            "Enter task number to delete (or 'q' to cancel): "
        ).strip()

        if choice.lower() == "q":
            print("Delete cancelled.")
            return

        if not choice.isdecimal():
            print("Invalid input. Please enter a valid number.")
            continue

        task_number = int(choice)
        if not 1 <= task_number <= len(tasks):
            print("Task number out of range. Please try again.")
            continue

        title = tasks[task_number - 1]["title"]
        confirm = input_func(f"Delete '{title}'? (y/n): ").strip().lower()
        if confirm == "y":
            removed = remove_task_by_number(tasks, task_number)
            print(f"Task '{removed['title']}' deleted successfully.")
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