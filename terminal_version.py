import csv
import os
import sys

def check_file_exist(file):
    if not os.path.exists(file) :
        with open(file, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([f"the {file} did not exist, but I created this file ✔️"])
            return True
    return True
    
def read_csv_file(file):
    if check_file_exist(file) == True:
        with open(file, "r", encoding="utf-8") as f :
            reader = csv.reader(f)
            for row in reader:
                if row :
                    print(row)
    else:
        print(f"the {file} not exist ❌")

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

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "add":
        add_task("TodoList.csv", " ".join(sys.argv[2:]))
    else:
        read_csv_file("TodoList.csv")
