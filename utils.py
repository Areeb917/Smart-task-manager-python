from datetime import date, datetime


RESET = "\033[0m"
BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
CYAN = "\033[96m"
TITLE_WIDTH = 32


def color_text(text, color):
    """Wrap text with a color code."""
    return f"{color}{text}{RESET}"


def print_header(title):
    """Print a simple section header."""
    line = "=" * len(title)
    print()
    print(color_text(title, CYAN))
    print(color_text(line, CYAN))


def print_banner(title, subtitle=""):
    """Print a banner at the top of the main menu."""
    lines = [title]
    if subtitle:
        lines.append(subtitle)

    width = max(len(line) for line in lines) + 4
    border = "+" + "=" * (width - 2) + "+"

    print()
    print(color_text(border, CYAN))
    for line in lines:
        print(color_text(f"| {line.ljust(width - 4)} |", CYAN))
    print(color_text(border, CYAN))


def print_menu(options):
    """Display a clean numbered menu."""
    print_header("Menu")
    for key, label in options:
        print(f" {color_text(key, YELLOW)}. {label}")


def print_message(message, message_type="info"):
    """Print messages in different colors."""
    colors = {
        "info": BLUE,
        "success": GREEN,
        "warning": YELLOW,
        "error": RED,
    }
    chosen_color = colors.get(message_type, BLUE)
    print(color_text(message, chosen_color))


def get_non_empty_input(prompt):
    """Keep asking until the user enters some text."""
    while True:
        value = input(prompt).strip()
        if value:
            return value

        print_message("Input cannot be empty.", "error")


def get_valid_date(prompt):
    """Get a date in YYYY-MM-DD format."""
    while True:
        date_text = input(prompt).strip()

        try:
            datetime.strptime(date_text, "%Y-%m-%d")
            return date_text
        except ValueError:
            print_message("Please enter the date in YYYY-MM-DD format.", "error")


def get_valid_priority(prompt):
    """Get a valid priority from the user."""
    valid_choices = {
        "1": "High",
        "2": "Medium",
        "3": "Low",
        "high": "High",
        "medium": "Medium",
        "low": "Low",
    }

    while True:
        choice = input(prompt).strip().lower()
        if choice in valid_choices:
            return valid_choices[choice]

        print_message("Please enter High, Medium, Low, or 1, 2, 3.", "error")


def get_task_id_input(prompt):
    """Get a positive integer task ID."""
    while True:
        value = input(prompt).strip()

        if value.isdigit() and int(value) > 0:
            return int(value)

        print_message("Please enter a valid positive task ID.", "error")


def get_task_status(task):
    """Return the current status text for a task."""
    if task.get("completed"):
        return "Completed"

    deadline = task.get("deadline", "No deadline")

    try:
        deadline_date = datetime.strptime(deadline, "%Y-%m-%d").date()
        if deadline_date < date.today():
            return "Overdue"
    except ValueError:
        return "Pending"

    return "Pending"


def shorten_text(text, width):
    """Shorten long text so the task table stays readable."""
    if len(text) <= width:
        return text

    return text[: width - 3] + "..."


def format_task(task):
    """Return one formatted row for the task table."""
    task_id = task.get("id", "-")
    title = shorten_text(task.get("title", "Untitled Task"), TITLE_WIDTH)
    deadline = task.get("deadline", "No deadline")
    priority = task.get("priority", "Low")
    status = get_task_status(task)

    row = (
        f"{str(task_id):<4}"
        f"{title:<34}"
        f"{deadline:<12}"
        f"{priority:<10}"
        f"{status}"
    )

    if status == "Completed":
        return color_text(row, GREEN)

    if status == "Overdue":
        return color_text(row, RED)

    if priority == "High":
        return color_text(row, YELLOW)

    return color_text(row, BLUE)


def display_tasks(tasks):
    """Print all tasks in a readable table."""
    if not tasks:
        print_message("No tasks found.", "warning")
        return

    header = f"{'ID':<4}{'Title':<34}{'Deadline':<12}{'Priority':<10}{'Status'}"
    print(color_text(header, CYAN))
    print(color_text("-" * len(header), CYAN))

    for task in tasks:
        print(format_task(task))


def display_summary(summary):
    """Show a quick summary of task counts."""
    summary_line = (
        f"Total: {summary['total']} | "
        f"Completed: {summary['completed']} | "
        f"Pending: {summary['pending']} | "
        f"Overdue: {summary['overdue']}"
    )
    print_header("Task Summary")
    print(color_text(summary_line, BLUE))


def pause():
    """Pause the program so the user can read the output."""
    input("\nPress Enter to continue...")
