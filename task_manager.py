import json
import argparse
from pathlib import Path

DATA_FILE = Path("tasks.json")


def load_tasks():
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text())
    return []


def save_tasks(tasks):
    DATA_FILE.write_text(json.dumps(tasks, indent=4))


def add_task(title):
    tasks = load_tasks()
    task_id = max([task["id"] for task in tasks], default=0) + 1

    tasks.append({
        "id": task_id,
        "title": title,
        "completed": False
    })

    save_tasks(tasks)
    return task_id


def complete_task(task_id):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks)
            return True

    return False


def delete_task(task_id):
    tasks = load_tasks()
    updated = [task for task in tasks if task["id"] != task_id]

    if len(updated) == len(tasks):
        return False

    save_tasks(updated)
    return True


def main():
    parser = argparse.ArgumentParser(description="Task Manager CLI")
    subparsers = parser.add_subparsers(dest="command")

    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("title")

    subparsers.add_parser("list")

    complete_parser = subparsers.add_parser("complete")
    complete_parser.add_argument("id", type=int)

    delete_parser = subparsers.add_parser("delete")
    delete_parser.add_argument("id", type=int)

    args = parser.parse_args()

    if args.command == "add":
        task_id = add_task(args.title)
        print(f"Task added successfully. ID: {task_id}")

    elif args.command == "list":
        tasks = load_tasks()

        if not tasks:
            print("No tasks found.")
        else:
            for task in tasks:
                status = "Completed" if task["completed"] else "Pending"
                print(f'{task["id"]}. {task["title"]} - {status}')

    elif args.command == "complete":
        if complete_task(args.id):
            print("Task marked as completed.")
        else:
            print("Task not found.")

    elif args.command == "delete":
        if delete_task(args.id):
            print("Task deleted successfully.")
        else:
            print("Task not found.")

    else:
        parser.print_help()


if __name__ == "__main__":
    main()

