# Project Report

## Problem Statement

Students often have to manage assignments, revision plans, project deadlines, and personal study goals at the same time. When everything is written in different places or only remembered mentally, it becomes easy to forget tasks or miss deadlines. This project solves that problem by giving students one simple command-line tool to store and manage their work.

## Why This Project Was Chosen

This project was chosen because it is practical, realistic, and easy to connect with student life. It also fits well with a Python Essentials course because it uses important beginner topics in a meaningful way. While building it, core Python concepts such as functions, loops, conditionals, file handling, lists, dictionaries, and error handling can all be practiced together in one project.

## Approach

The project uses a modular structure so that each file has a clear purpose:

- `main.py` handles the menu and user interaction
- `task_manager.py` handles task logic such as add, delete, search, sort, save, load, and summary counts
- `utils.py` handles helper functions such as input validation, formatting, task display, and colored messages

Tasks are stored in a JSON file so that they remain available even after the program is closed. The design stays simple, but the features are useful enough to show a realistic command-line application.

## Key Features

- Add tasks with title, deadline, and priority
- View all tasks in a cleaner table format
- Mark tasks as completed
- Delete tasks
- Save and load tasks using a JSON file
- Show overdue tasks
- Sort tasks by deadline or priority
- Search tasks by keyword
- View a task summary with total, completed, pending, and overdue counts

## Challenges Faced

- Keeping the code beginner-friendly while still making the program feel polished
- Handling invalid input without letting the program crash
- Improving the command-line interface so it looks organized and easy to use
- Making sure saved task data can still be loaded safely if the file contains unexpected values

## What Was Learned

Through this project, the following concepts were practiced and understood better:

- Writing modular Python code
- Working with JSON files
- Using lists and dictionaries to manage data
- Taking user input and validating it
- Creating reusable functions
- Handling file-related and input-related errors
- Improving readability through better formatting and smaller helper functions
- Building a realistic real-world command-line application

## Future Improvements

- Add an option to edit an existing task instead of only deleting it
- Add task categories or tags
- Export tasks to CSV as an additional file format
- Add a small productivity report showing recent completed tasks

## Conclusion

This project shows how Python fundamentals can be used to solve a real and relatable problem. It is simple enough for a course project, but polished enough to be useful, presentable, and suitable for a strong GitHub portfolio submission.
