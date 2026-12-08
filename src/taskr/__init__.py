import argparse
import json
from pathlib import Path

TASKS_PATH = Path.home() / ".taskr" / "tasks.json"

# Reads the saved tasks from the file; empty list if there's no file yet.
def load_tasks(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return json.loads(path.read_text())


def save_tasks(tasks: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(tasks, indent=2))


def next_id(tasks: list[dict]) -> int:
    return max((task["id"] for task in tasks), default=0) + 1


def add_task(text: str, path: Path) -> dict:
    tasks = load_tasks(path)
    task = {"id": next_id(tasks), "text": text, "status": "open"}
    tasks.append(task)
    save_tasks(tasks, path)
    return task


def format_task(task: dict) -> str:
    return f"{task['id']} [{task['status']}] {task['text']}"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="taskr", description="A command-line task tracker.")
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add", help="save a new task")
    add.add_argument("text", help="what the task is")
    commands.add_parser("list", help="show all tasks")
    return parser


def main(argv: list[str] | None = None, tasks_path: Path = TASKS_PATH) -> None:
    args = build_parser().parse_args(argv)
    if args.command == "add":
        task = add_task(args.text, tasks_path)
        print(f"Added task {task['id']}: {task['text']}")
    elif args.command == "list":
        tasks = load_tasks(tasks_path)
        if not tasks:
            print("No tasks yet.")
        for task in tasks:
            print(format_task(task))
