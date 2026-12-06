import csv
import os
import sys

HEADER_PREFIX = "the "
HEADER_SUFFIX = " did not exist, but I created this file ✔️"


def check_file_exist(file):
    if not os.path.exists(file) :
        with open(file, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([f"the {file} did not exist, but I created this file ✔️"])
            return True
    return True


def _is_header_row(file, row):
    """True when the row is the auto-created 'file did not exist' notice."""
    return (
        len(row) == 1
        and row[0].startswith(HEADER_PREFIX)
        and row[0].endswith(HEADER_SUFFIX)
        and file in row[0]
    )


def read_tasks(file):
    """Return the task rows of the CSV, skipping the auto-created header row."""
    check_file_exist(file)
    with open(file, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        return [row for row in reader if row and not _is_header_row(file, row)]


def read_csv_file(file):
    if check_file_exist(file) == True:
        with open(file, "r", encoding="utf-8") as f :
            reader = csv.reader(f)
            for row in reader:
                if row :
                    print(row)
    else:
        print(f"the {file} not exist ❌")


def list_tasks(file):
    """Print the tasks as a numbered list, without the header row."""
    tasks = read_tasks(file)
    if not tasks:
        print("no tasks yet — add one with: python terminal_version.py add <task>")
        return
    for number, row in enumerate(tasks, start=1):
        print(f"{number}. {row[0]}")


def add_task(file, task):
    """Append a new task to the CSV todo list.

    Creates the file first (with the same header row as check_file_exist)
    when it does not exist yet, so the list is never lost.
    """
    check_file_exist(file)
    with open(file, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([task])
    print(f"added: {task}")


def delete_task(file, number):
    """Remove the task with the given list number (as shown by list_tasks)."""
    check_file_exist(file)
    with open(file, "r", encoding="utf-8") as f:
        rows = [row for row in csv.reader(f) if row]
    tasks = [row for row in rows if not _is_header_row(file, row)]
    if number < 1 or number > len(tasks):
        print(f"no task number {number} — there are {len(tasks)} task(s)")
        return False
    removed = tasks.pop(number - 1)
    header = [row for row in rows if _is_header_row(file, row)]
    with open(file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(header + tasks)
    print(f"deleted: {removed[0]}")
    return True


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "add":
        add_task("TodoList.csv", " ".join(sys.argv[2:]))
    elif len(sys.argv) > 1 and sys.argv[1] == "list":
        list_tasks("TodoList.csv")
    elif len(sys.argv) > 2 and sys.argv[1] == "delete":
        try:
            delete_task("TodoList.csv", int(sys.argv[2]))
        except ValueError:
            print("usage: python terminal_version.py delete <task number>")
    else:
        list_tasks("TodoList.csv")
