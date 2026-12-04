cat << 'EOF' > README.md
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
