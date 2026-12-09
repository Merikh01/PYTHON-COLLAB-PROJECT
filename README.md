# Python Collaboration Project - 404: Group Not Found

A simple command-line To-Do List application developed collaboratively in Python using Git and GitHub. Users can add new tasks, view all tasks with their completion status, mark tasks as completed, and delete tasks from the list.

## Group Members

| Role | Full Name | Student ID (NIM) | GitHub Account |
| :--- | :--- | :--- | :--- |
| Project Maintainer (`main.py & todo_complete.py`) | Taqwa Ramadhan Winata | 260211060045 | [@Merikh01](https://github.com/Merikh01) |
| Member (`todo_add.py`) | Abiel Trystan | 260211060001 | [@Ee3bie](https://github.com/Ee3bie) |
| Member (`todo_view.py`) | Briliant Manuel Wisamsur | 260211060086 | [@brilliantmanuel-cpu](https://github.com/brilliantmanuel-cpu) |
| Member (`todo_delete.py`) | Matthew Braenden Lee | 260211060037 | [@PreuBenBall](https://github.com/PreuBenBall) |

## Features

- Add a new task with empty-input validation
- View all tasks with completion status (`[ ]` / `[x]`)
- Mark a task as completed with input validation
- Delete a task by number with confirmation and cancel option

## Project Structure

- `main.py` - Main menu loop and entry point of the application
- `todo_add.py` - Module for adding new tasks
- `todo_view.py` - Module for viewing tasks
- `todo_complete.py` - Module for marking tasks as completed
- `todo_delete.py` - Module for deleting tasks from the list

## How to Run the Program

1. Clone the repository:
   git clone https://github.com/Merikh01/PYTHON-COLLAB-PROJECT.git

2. Navigate into the project directory:
   cd PYTHON-COLLAB-PROJECT

3. Run the application:
   python main.py

## How to Run Doctests

python -m doctest -v todo_add.py
python -m doctest -v todo_view.py
python -m doctest -v todo_complete.py
python -m doctest -v todo_delete.py
python -m doctest -v main.py

Or run all modules together:
python -m doctest -v todo_add.py todo_view.py todo_complete.py todo_delete.py main.py

## Documentation & PR Workflow

1. Create a docs/<topic> branch from an updated main branch.

2. Add Google-style docstrings, type hints, and Examples: doctests while preserving CLI behavior.

3. Verify with python -m doctest -v <file> and python main.py.

4. Open a Pull Request to main including ## What changed, ## Why, and ## How to test, complete review comments, and merge.