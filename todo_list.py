# todo_list.py
import os

TASKS_FILE = "tasks.txt"

def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as f:
            return f.read().splitlines()
    return []

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        f.write("\n".join(tasks))

def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks! Add one with: add <task>")
    else:
        print("\nTo-Do List:")
        for i, task in enumerate(tasks, 1):
            status = "Done" if task.startswith("[x]") else "Pending"
            print(f"  {i}. {task} [{status}]")

def main():
    tasks = load_tasks()
    print("To-Do List CLI — Commands: add, done, delete, list, quit")

    while True:
        cmd = input("\n> ").strip().lower()

        if cmd.startswith("add "):
            task = cmd[4:].strip()
            if task:
                tasks.append(task)
                save_tasks(tasks)
                print(f"Added: {task}")
            else:
                print("Add what?")

        elif cmd == "list":
            show_tasks(tasks)

        elif cmd.startswith("done "):
            try:
                idx = int(cmd.split()[1]) - 1
                if 0 <= idx < len(tasks) and not tasks[idx].startswith("[x]"):
                    tasks[idx] = "[x] " + tasks[idx][4:] if tasks[idx].startswith("[ ]") else "[x] " + tasks[idx]
                    save_tasks(tasks)
                    print("Marked as done!")
                else:
                    print("Invalid or already done.")
            except:
                print("Usage: done <number>")

        elif cmd.startswith("delete "):
            try:
                idx = int(cmd.split()[1]) - 1
                if 0 <= idx < len(tasks):
                    removed = tasks.pop(idx)
                    save_tasks(tasks)
                    print(f"Deleted: {removed}")
                else:
                    print("Invalid number.")
            except:
                print("Usage: delete <number>")

        elif cmd == "quit":
            print("Saved. Goodbye!")
            break

        else:
            print("Commands: add <task>, list, done <num>, delete <num>, quit")

if __name__ == "__main__":
    main()