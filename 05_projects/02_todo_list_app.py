"""
CLI To-Do List App
-------------------
Add / remove / list / mark-done tasks, persisted to a local JSON file
(todo_data.json, created in this same folder) so your list survives
between runs. Demonstrates file I/O + JSON + simple CRUD logic.
"""

import json
import os

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "todo_data.json")


def load_tasks() -> list[dict]:
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_tasks(tasks: list[dict]):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)


def add_task(tasks: list[dict], title: str) -> list[dict]:
    new_id = (max((t["id"] for t in tasks), default=0)) + 1
    tasks.append({"id": new_id, "title": title, "done": False})
    return tasks


def remove_task(tasks: list[dict], task_id: int) -> list[dict]:
    return [t for t in tasks if t["id"] != task_id]


def mark_done(tasks: list[dict], task_id: int) -> list[dict]:
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
    return tasks


def print_tasks(tasks: list[dict]):
    if not tasks:
        print("(no tasks yet)")
        return
    for t in tasks:
        status = "x" if t["done"] else " "
        print(f"[{status}] #{t['id']} {t['title']}")


def demo():
    """Deterministic demo showing the whole lifecycle, using a throwaway list
    (does not touch the persisted file), so running this script is repeatable."""
    print("=== In-memory demo (not saved) ===")
    tasks: list[dict] = []
    tasks = add_task(tasks, "Learn Python file I/O")
    tasks = add_task(tasks, "Learn JSON handling")
    tasks = add_task(tasks, "Build a real project")
    print("\nAfter adding 3 tasks:")
    print_tasks(tasks)

    tasks = mark_done(tasks, 1)
    print("\nAfter marking #1 done:")
    print_tasks(tasks)

    tasks = remove_task(tasks, 2)
    print("\nAfter removing #2:")
    print_tasks(tasks)


def interactive():
    print("\n=== Persistent To-Do List (saved to todo_data.json) ===")
    tasks = load_tasks()
    print("Current tasks:")
    print_tasks(tasks)

    print("\nCommands: add <text> | done <id> | remove <id> | list | quit")
    while True:
        cmd = input("\n> ").strip()
        if not cmd:
            continue
        if cmd == "quit":
            break
        elif cmd == "list":
            print_tasks(tasks)
        elif cmd.startswith("add "):
            tasks = add_task(tasks, cmd[4:].strip())
            save_tasks(tasks)
            print("Added.")
        elif cmd.startswith("done "):
            try:
                tasks = mark_done(tasks, int(cmd[5:].strip()))
                save_tasks(tasks)
                print("Marked done.")
            except ValueError:
                print("Usage: done <id>")
        elif cmd.startswith("remove "):
            try:
                tasks = remove_task(tasks, int(cmd[7:].strip()))
                save_tasks(tasks)
                print("Removed.")
            except ValueError:
                print("Usage: remove <id>")
        else:
            print("Unknown command.")


if __name__ == "__main__":
    demo()
    try:
        interactive()
    except (EOFError, KeyboardInterrupt):
        print("\nExited.")
