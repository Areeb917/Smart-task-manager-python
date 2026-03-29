import json
import os
from datetime import date, datetime


PRIORITY_ORDER = {
    "High": 1,
    "Medium": 2,
    "Low": 3,
}


def normalize_task(task, fallback_id):
    """Clean a loaded task so one broken record does not break the app."""
    if not isinstance(task, dict):
        return None

    task_id = task.get("id")
    if not isinstance(task_id, int) or task_id <= 0:
        task_id = fallback_id

    title = str(task.get("title", "Untitled Task")).strip() or "Untitled Task"
    deadline = str(task.get("deadline", "")).strip()
    priority = str(task.get("priority", "Low")).title()

    if priority not in PRIORITY_ORDER:
        priority = "Low"

    normalized_task = {
        "id": task_id,
        "title": title,
        "deadline": deadline,
        "priority": priority,
        "completed": bool(task.get("completed", False)),
        "created_at": task.get("created_at", ""),
    }

    if task.get("completed_at"):
        normalized_task["completed_at"] = task["completed_at"]

    return normalized_task


def load_tasks(file_path):
    """Load tasks from a JSON file."""
    if not os.path.exists(file_path):
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            tasks = json.load(file)

        if isinstance(tasks, list):
            cleaned_tasks = []
            used_ids = set()

            for task in tasks:
                normalized_task = normalize_task(task, len(cleaned_tasks) + 1)

                if not normalized_task:
                    continue

                while normalized_task["id"] in used_ids:
                    normalized_task["id"] += 1

                used_ids.add(normalized_task["id"])
                cleaned_tasks.append(normalized_task)

            return cleaned_tasks
    except (json.JSONDecodeError, OSError):
        pass

    return []


def save_tasks(tasks, file_path):
    """Save tasks to a JSON file."""
    try:
        folder = os.path.dirname(file_path)
        if folder:
            os.makedirs(folder, exist_ok=True)

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4)

        return True
    except OSError:
        return False


def get_next_task_id(tasks):
    """Return the next available task ID."""
    if not tasks:
        return 1

    highest_id = 0
    for task in tasks:
        current_id = task.get("id", 0)
        if current_id > highest_id:
            highest_id = current_id

    return highest_id + 1


def add_task(tasks, title, deadline, priority):
    """Create a task dictionary and add it to the list."""
    task = {
        "id": get_next_task_id(tasks),
        "title": title,
        "deadline": deadline,
        "priority": priority,
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

    tasks.append(task)
    return task


def mark_task_completed(tasks, task_id):
    """Change the status of a task to completed."""
    for task in tasks:
        if task.get("id") == task_id:
            if task.get("completed"):
                return False, "This task is already marked as completed."

            task["completed"] = True
            task["completed_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            return True, "Task marked as completed."

    return False, "Task ID not found."


def delete_task(tasks, task_id):
    """Delete a task from the list by ID."""
    for index, task in enumerate(tasks):
        if task.get("id") == task_id:
            deleted_title = task.get("title", "Task")
            tasks.pop(index)
            return True, f"'{deleted_title}' was deleted successfully."

    return False, "Task ID not found."


def parse_deadline(deadline_text):
    """Convert a string deadline into a date object."""
    try:
        return datetime.strptime(deadline_text, "%Y-%m-%d").date()
    except (TypeError, ValueError):
        return None


def get_overdue_tasks(tasks):
    """Return all incomplete tasks whose deadline has passed."""
    overdue_tasks = []
    today = date.today()

    for task in tasks:
        deadline = parse_deadline(task.get("deadline"))
        if deadline and deadline < today and not task.get("completed"):
            overdue_tasks.append(task)

    return overdue_tasks


def get_task_summary(tasks):
    """Return simple task counts for the dashboard and summary view."""
    completed_count = 0

    for task in tasks:
        if task.get("completed"):
            completed_count += 1

    overdue_count = len(get_overdue_tasks(tasks))

    return {
        "total": len(tasks),
        "completed": completed_count,
        "pending": len(tasks) - completed_count,
        "overdue": overdue_count,
    }


def get_sorted_tasks(tasks, sort_by):
    """Return a new sorted list without changing the original list."""
    tasks_copy = list(tasks)

    if sort_by == "priority":
        return sorted(
            tasks_copy,
            key=lambda task: (
                task.get("completed", False),
                PRIORITY_ORDER.get(task.get("priority", "Low"), 3),
                parse_deadline(task.get("deadline")) or date.max,
            ),
        )

    if sort_by == "deadline":
        return sorted(
            tasks_copy,
            key=lambda task: (
                task.get("completed", False),
                parse_deadline(task.get("deadline")) or date.max,
                PRIORITY_ORDER.get(task.get("priority", "Low"), 3),
            ),
        )

    return tasks_copy


def search_tasks(tasks, keyword):
    """Return tasks that match a keyword in common task fields."""
    matching_tasks = []
    keyword = keyword.lower()

    for task in tasks:
        searchable_text = " ".join(
            [
                str(task.get("title", "")),
                str(task.get("priority", "")),
                str(task.get("deadline", "")),
                "completed" if task.get("completed") else "pending",
            ]
        ).lower()

        if keyword in searchable_text:
            matching_tasks.append(task)

    return matching_tasks
