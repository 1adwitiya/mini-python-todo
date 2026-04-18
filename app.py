from __future__ import annotations

import argparse
import json
from pathlib import Path


TASKS_FILE = Path("tasks.json")


def load_tasks(file_path: Path = TASKS_FILE) -> list[dict]:
    if not file_path.exists():
        return []

    with file_path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def save_tasks(tasks: list[dict], file_path: Path = TASKS_FILE) -> None:
    with file_path.open("w", encoding="utf-8") as handle:
        json.dump(tasks, handle, indent=2)


def add_task(text: str, file_path: Path = TASKS_FILE) -> None:
    tasks = load_tasks(file_path)
    tasks.append({"text": text, "done": False})
    save_tasks(tasks, file_path)
    print(f'Added: "{text}"')


def list_tasks(file_path: Path = TASKS_FILE) -> None:
    tasks = load_tasks(file_path)
    if not tasks:
        print("No tasks yet.")
        return

    for index, task in enumerate(tasks, start=1):
        marker = "x" if task["done"] else " "
        print(f"{index}. [{marker}] {task['text']}")


def complete_task(task_number: int, file_path: Path = TASKS_FILE) -> None:
    tasks = load_tasks(file_path)
    task = tasks[task_number - 1]
    task["done"] = True
    save_tasks(tasks, file_path)
    print(f'Completed: "{task["text"]}"')


def remove_task(task_number: int, file_path: Path = TASKS_FILE) -> None:
    tasks = load_tasks(file_path)
    task = tasks.pop(task_number - 1)
    save_tasks(tasks, file_path)
    print(f'Removed: "{task["text"]}"')


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="A tiny command-line todo app.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("text", help="Task description")

    subparsers.add_parser("list", help="List all tasks")

    done_parser = subparsers.add_parser("done", help="Mark a task as done")
    done_parser.add_argument("task_number", type=int, help="Task number from the list")

    remove_parser = subparsers.add_parser("remove", help="Remove a task")
    remove_parser.add_argument("task_number", type=int, help="Task number from the list")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    try:
        if args.command == "add":
            add_task(args.text)
        elif args.command == "list":
            list_tasks()
        elif args.command == "done":
            complete_task(args.task_number)
        elif args.command == "remove":
            remove_task(args.task_number)
    except IndexError:
        print("That task number does not exist.")


if __name__ == "__main__":
    main()
