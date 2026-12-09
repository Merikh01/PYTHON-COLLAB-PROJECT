"""Mark tasks as completed in the command-line To-Do List application."""

from typing import Callable


def mark_task_completed(
    tasks: list[dict[str, object]],
    task_number: int,
) -> dict[str, object]:
    """Mark a task as completed using its 1-based list number.

    Args:
        tasks: Mutable list of task dictionaries.
        task_number: One-based position of the task to mark as completed.

    Returns:
        The updated task dictionary with ``completed`` set to ``True``.

    Raises:
        IndexError: If ``task_number`` is outside ``1..len(tasks)``.

    Examples:
        >>> items = [
        ...     {"title": "Learn Git", "completed": False},
        ...     {"title": "Build To-Do App", "completed": False},
        ... ]
        >>> mark_task_completed(items, 1)
        {'title': 'Learn Git', 'completed': True}
        >>> mark_task_completed(items, 5)
        Traceback (most recent call last):
            ...
        IndexError: Task number out of range.
    """
    index = task_number - 1
    if not 0 <= index < len(tasks):
        raise IndexError("Task number out of range.")

    tasks[index]["completed"] = True
    return tasks[index]


def complete_task(
    tasks: list[dict[str, object]],
    input_func: Callable[[str], str] = input,
) -> None:
    """Prompt the user for a task number and mark it as completed.

    Args:
        tasks: Mutable list of task dictionaries to update in place.
        input_func: Callable used to read user prompts; defaults to ``input``.

    Examples:
        >>> complete_task([])
        No tasks available to complete.
        >>> items = [{"title": "Learn Git", "completed": False}]
        >>> complete_task(items, input_func=lambda _: "1")
        Task 'Learn Git' marked as completed.
        >>> items
        [{'title': 'Learn Git', 'completed': True}]
    """
    if not tasks:
        print("No tasks available to complete.")
        return

    while True:
        choice = input_func("Enter task number to mark as completed: ").strip()
        if not choice.isdigit():
            print("Invalid input. Please enter a valid number.")
            continue

        task_number = int(choice)
        if 1 <= task_number <= len(tasks):
            updated = mark_task_completed(tasks, task_number)
            print(f"Task '{updated['title']}' marked as completed.")
            return

        print("Task number out of range. Please try again.")


if __name__ == "__main__":
    sample_tasks: list[dict[str, object]] = [{"title": "Learn Git", "completed": False}]
    complete_task(sample_tasks)
    print("Updated tasks:", sample_tasks)
