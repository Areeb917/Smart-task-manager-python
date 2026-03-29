# Smart Student Task & Time Manager

A beginner-to-intermediate Python CLI project for managing study tasks, deadlines, and daily productivity. The project is simple enough for a Python Essentials course, but practical enough to feel like a real student tool.

## Features

- Add new tasks with a title, deadline, and priority
- View tasks in a cleaner table layout
- Mark tasks as completed
- Delete tasks by task ID
- Search tasks using a keyword
- Show overdue tasks
- Sort tasks by deadline or priority
- View a task summary with total, completed, pending, and overdue counts
- Save tasks to `data/tasks.json`
- Load saved tasks automatically when the program starts
- Use simple ANSI colors for a more readable command-line interface

## Project Structure

```text
Smart Student Task & Time Manager/
|-- main.py
|-- task_manager.py
|-- utils.py
|-- data/
|   `-- tasks.json
|-- README.md
`-- report.md
```

## How To Run

1. Make sure Python 3 is installed.
2. Open a terminal in the project folder.
3. Run the following command:

```bash
python main.py
```

## Example Usage

```text
+=====================================================+
| Smart Student Task & Time Manager                  |
| Plan better, study smarter from your terminal.     |
+=====================================================+

Task Summary
============
Total: 3 | Completed: 1 | Pending: 2 | Overdue: 1

Menu
====
 1. Add task
 2. View all tasks
 3. Mark task as completed
 4. Delete task
 5. Show overdue tasks
 6. Sort tasks
 7. Search tasks
 8. View task summary
 9. Save tasks now
 0. Exit
```

Example flow:

1. Add a task from the main menu.
2. View all tasks to check deadlines and status.
3. Search for a task by keyword when the task list gets longer.
4. Mark completed tasks so the summary stays updated.

## 📷 Screenshots

### Main Menu
![Main Menu](Screenshots/0. Exit.png)

### Adding a Task
![Adding a Task](Screenshots/1. Add task.png)

### Task List View
![Task List View](Screenshots/2. View all tasks.png)

### Task List Output
![Task List Output](Screenshots/2. View all tasks output.png)

### Marking a Task as Completed
![Completed Tasks](Screenshots/3. Mark task as completed.png)

### Sorted Tasks View
![Sorted Tasks View](Screenshots/6. Sort tasks.png)

### Summary View
![Summary View](Screenshots/8. View task summary.png)

### Task Added Confirmation
![Task Added Confirmation](Screenshots/Task 'Read Python Essentials PPT' added successfully..png)

## Tech Used

- Python 3
- Standard library only:
  - `json`
  - `os`
  - `datetime`

## Future Improvements

- Add an option to edit existing tasks
- Add task categories such as study, personal, or exam
- Export tasks to CSV
- Add a small weekly productivity report
