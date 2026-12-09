"""Add new tasks to the command-line To-Do List application."""

from typing import Callable


def create_task(title: str) -> dict[str, object]:
    """Create a new task dictionary from a non-empty title.

    Args:
        title: Task title after stripping leading and trailing whitespace.

    Returns:
        A task dictionary with ``title`` set to the cleaned text and
        ``completed`` initialized to ``False``.

    Raises:
        ValueError: If ``title`` is empty or contains only whitespace.

    Examples:
        >>> create_task("Finish lab report")
        {'title': 'Finish lab report', 'completed': False}
        >>> create_task("   Buy groceries   ")
        {'title': 'Buy groceries', 'completed': False}
    """
    cleaned_title = title.strip()
    if not cleaned_title:
        raise ValueError("Task title cannot be empty.")
    return {"title": cleaned_title, "completed": False}


def add_task(
    tasks: list[dict[str, object]],
    input_func: Callable[[str], str] = input,
) -> None:
    """Prompt the user for a task title and append it to the task list.

    Args:
        tasks: Existing list of task dictionaries modified in place.
        input_func: Input provider used to read the task title; defaults to
            the built-in ``input`` function to support automated testing.

    Examples:
        >>> sample: list[dict[str, object]] = []
        >>> answers = iter(["", "Write README"])
        >>> add_task(sample, lambda _: next(answers))
        Task title cannot be empty. Please try again.
        Task 'Write README' added successfully.
        >>> sample
        [{'title': 'Write README', 'completed': False}]
    """
    # Loop until a non-empty title is entered so invalid tasks are never stored.
    while True:
        raw_title = input_func("Enter task title: ")
        try:
            task = create_task(raw_title)
        except ValueError:
            print("Task title cannot be empty. Please try again.")
            continue

        tasks.append(task)
        print(f"Task '{task['title']}' added successfully.")
        return


if __name__ == "__main__":
    sample_tasks: list[dict[str, object]] = []
    add_task(sample_tasks)
    print("Current tasks:", sample_tasks)