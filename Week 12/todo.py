import sys
import os

FILENAME = "todo.txt"

def main():
    if len(sys.argv) < 2:
        return

    cmd = sys.argv[1]

    if cmd == "add":
        task = " ".join(sys.argv[2:])
        with open(FILENAME, "a") as f:
            f.write(task + "\n")
        print("Task added.")

    elif cmd == "list":
        if not os.path.exists(FILENAME):
            print("No tasks.")
            return
        with open(FILENAME, "r") as f:
            tasks = [t.strip() for t in f.readlines()]
        if not tasks:
            print("No tasks.")
            return
        for i, t in enumerate(tasks, 1):
            print(f"{i}. {t}")

    elif cmd == "delete":
        if not os.path.exists(FILENAME):
            return
        index = int(sys.argv[2])
        with open(FILENAME, "r") as f:
            tasks = f.readlines()
        if 1 <= index <= len(tasks):
            del tasks[index - 1]
            with open(FILENAME, "w") as f:
                f.writelines(tasks)
            print("Task deleted.")

if __name__ == "__main__":
    main()
