"""Module for adding new tasks to the To-Do List."""


def add_task(tasks: list[dict[str, object]]) -> None:
    """Prompt the user for a task title and append it if non-empty."""
    while True:
        title = input("Enter task title: ").strip()
        if title:
            tasks.append({"title": title, "completed": False})
            print(f"Task '{title}' added successfully.")
            return
        print("Task title cannot be empty. Please try again.")


if __name__ == "__main__":
    sample_tasks: list[dict[str, object]] = []
    add_task(sample_tasks)
    print("Current tasks:", sample_tasks)
