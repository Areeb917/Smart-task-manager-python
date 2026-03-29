import os

from task_manager import (
    add_task,
    delete_task,
    get_overdue_tasks,
    get_sorted_tasks,
    get_task_summary,
    load_tasks,
    mark_task_completed,
    save_tasks,
    search_tasks,
)
from utils import (
    display_summary,
    display_tasks,
    get_non_empty_input,
    get_task_id_input,
    get_valid_date,
    get_valid_priority,
    pause,
    print_banner,
    print_header,
    print_menu,
    print_message,
)


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data", "tasks.json")
MENU_OPTIONS = [
    ("1", "Add task"),
    ("2", "View all tasks"),
    ("3", "Mark task as completed"),
    ("4", "Delete task"),
    ("5", "Show overdue tasks"),
    ("6", "Sort tasks"),
    ("7", "Search tasks"),
    ("8", "View task summary"),
    ("9", "Save tasks now"),
    ("0", "Exit"),
]


def save_with_feedback(tasks):
    """Save tasks and show a simple message."""
    if save_tasks(tasks, DATA_FILE):
        print_message("Tasks saved successfully.", "success")
        return True

    print_message("Could not save tasks to the file.", "error")
    return False


def show_menu(tasks):
    """Display the main menu and a quick task summary."""
    print_banner(
        "Smart Student Task & Time Manager",
        "Plan better, study smarter from your terminal.",
    )
    display_summary(get_task_summary(tasks))
    print_menu(MENU_OPTIONS)


def handle_add_task(tasks):
    """Get task details from the user and add the task."""
    print_header("Add New Task")
    title = get_non_empty_input("Enter task title: ")
    deadline = get_valid_date("Enter deadline (YYYY-MM-DD): ")
    priority = get_valid_priority(
        "Enter priority (High / Medium / Low or 1 / 2 / 3): "
    )

    new_task = add_task(tasks, title, deadline, priority)
    print_message(f"Task '{new_task['title']}' added successfully.", "success")
    save_with_feedback(tasks)
    pause()


def handle_view_tasks(tasks):
    """Display all tasks in their current order."""
    print_header("All Tasks")
    display_tasks(tasks)
    if tasks:
        print_message(f"Showing {len(tasks)} task(s).", "info")
    pause()


def handle_mark_completed(tasks):
    """Mark a task as completed using its ID."""
    print_header("Mark Task As Completed")
    if not tasks:
        print_message("There are no tasks to update.", "warning")
        pause()
        return

    display_tasks(tasks)
    task_id = get_task_id_input("Enter the task ID to mark as completed: ")
    success, message = mark_task_completed(tasks, task_id)
    print_message(message, "success" if success else "error")

    if success:
        save_with_feedback(tasks)

    pause()


def handle_delete_task(tasks):
    """Delete a task using its ID."""
    print_header("Delete Task")
    if not tasks:
        print_message("There are no tasks to delete.", "warning")
        pause()
        return

    display_tasks(tasks)
    task_id = get_task_id_input("Enter the task ID to delete: ")
    success, message = delete_task(tasks, task_id)
    print_message(message, "success" if success else "error")

    if success:
        save_with_feedback(tasks)

    pause()


def handle_overdue_tasks(tasks):
    """Display only overdue tasks."""
    print_header("Overdue Tasks")
    overdue_tasks = get_overdue_tasks(tasks)

    if overdue_tasks:
        display_tasks(overdue_tasks)
    else:
        print_message("No overdue tasks right now. Nice work!", "success")

    pause()


def handle_sort_tasks(tasks):
    """Sort tasks for viewing by deadline or priority."""
    print_header("Sort Tasks")
    if not tasks:
        print_message("There are no tasks to sort.", "warning")
        pause()
        return

    print_menu(
        [
            ("1", "Sort by priority"),
            ("2", "Sort by deadline"),
        ]
    )

    choice = input("Choose an option: ").strip()

    if choice == "1":
        sorted_tasks = get_sorted_tasks(tasks, "priority")
        print_header("Tasks Sorted By Priority")
        display_tasks(sorted_tasks)
    elif choice == "2":
        sorted_tasks = get_sorted_tasks(tasks, "deadline")
        print_header("Tasks Sorted By Deadline")
        display_tasks(sorted_tasks)
    else:
        print_message("Invalid sort option.", "error")

    pause()


def handle_search_tasks(tasks):
    """Search tasks by a keyword in common task fields."""
    print_header("Search Tasks")
    if not tasks:
        print_message("There are no tasks to search.", "warning")
        pause()
        return

    keyword = get_non_empty_input("Enter a keyword to search: ")
    matching_tasks = search_tasks(tasks, keyword)

    if matching_tasks:
        print_message(
            f"Found {len(matching_tasks)} matching task(s) for '{keyword}'.",
            "success",
        )
        display_tasks(matching_tasks)
    else:
        print_message(f"No tasks matched '{keyword}'.", "warning")

    pause()


def handle_task_summary(tasks):
    """Show a summary of all tasks."""
    display_summary(get_task_summary(tasks))
    pause()


def main():
    """Run the task manager application."""
    tasks = load_tasks(DATA_FILE)
    print_message(f"Loaded {len(tasks)} task(s) from the saved file.", "success")

    try:
        while True:
            show_menu(tasks)
            choice = input("Choose an option: ").strip()

            if choice == "1":
                handle_add_task(tasks)
            elif choice == "2":
                handle_view_tasks(tasks)
            elif choice == "3":
                handle_mark_completed(tasks)
            elif choice == "4":
                handle_delete_task(tasks)
            elif choice == "5":
                handle_overdue_tasks(tasks)
            elif choice == "6":
                handle_sort_tasks(tasks)
            elif choice == "7":
                handle_search_tasks(tasks)
            elif choice == "8":
                handle_task_summary(tasks)
            elif choice == "9":
                save_with_feedback(tasks)
                pause()
            elif choice == "0":
                print_message("Thank you for using the task manager.", "info")
                break
            else:
                print_message("Please choose a valid menu option.", "error")
                pause()
    except (KeyboardInterrupt, EOFError):
        print()
        print_message("Program closed by the user.", "warning")
    finally:
        if not save_tasks(tasks, DATA_FILE):
            print_message("Could not save tasks before exit.", "error")


if __name__ == "__main__":
    main()
