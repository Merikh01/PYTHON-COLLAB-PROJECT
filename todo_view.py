"""Display tasks in the command-line To-Do List application."""


def format_task(number: int, task: dict[str, object]) -> str:
    """Format a single task entry with its 1-based index and status box.

    Args:
        number: One-based position of the task in the displayed list.
        task: Task dictionary containing ``title`` and ``completed`` keys.

    Returns:
        A formatted line representing the task index, completion marker
        (``[x]`` or ``[ ]``), and title.

    Raises:
        ValueError: If ``number`` is less than 1.

    Examples:
        >>> format_task(1, {"title": "Learn Git", "completed": False})
        '  1. [ ] Learn Git'
        >>> format_task(2, {"title": "Build To-Do App", "completed": True})
        '  2. [x] Build To-Do App'
    """
    if number < 1:
        raise ValueError("Task number must be at least 1.")

    status = "x" if task["completed"] else " "
    return f"  {number}. [{status}] {task['title']}"


def view_tasks(tasks: list[dict[str, object]]) -> None:
    """Display all tasks with their index and completion status.

    Args:
        tasks: List of task dictionaries to render to standard output.

    Examples:
        >>> view_tasks([])
        No tasks available.
        >>> sample = [
        ...     {"title": "Learn Git", "completed": False},
        ...     {"title": "Build To-Do App", "completed": True},
        ... ]
        >>> view_tasks(sample)
        Your tasks:
          1. [ ] Learn Git
          2. [x] Build To-Do App
    """
    if not tasks:
        print("No tasks available.")
        return

    print("Your tasks:")
    for number, task in enumerate(tasks, start=1):
        print(format_task(number, task))


if __name__ == "__main__":
    sample_tasks: list[dict[str, object]] = [
        {"title": "Learn Git", "completed": False},
        {"title": "Build To-Do App", "completed": True},
    ]
    view_tasks(sample_tasks)