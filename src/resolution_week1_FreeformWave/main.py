import argparse
import sys
import os
import json

TODO_FILE = "todo.json"
def load_tasks():
    if not os.path.exists(TODO_FILE):
        return []
    with open(TODO_FILE, "r") as file:
        return json.load(file)

COMPLETED_FILE = "completed_tasks.json"
def load_completed():
    if not os.path.exists(COMPLETED_FILE):
        return []
    with open(COMPLETED_FILE, "r") as file:
        return json.load(file)

todo = load_tasks()
def save_todo_list(todoList=todo):
    with open(TODO_FILE, "w") as file:
        json.dump(todoList, file, indent=2)

completed = load_completed()
def save_completed_list(completedList=completed):
    with open(COMPLETED_FILE, "w") as file:
        json.dump(completedList, file, indent=2)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("task", type=str, nargs="?", help="Task to Add...")
    parser.add_argument("-l", "--list", help="Outputs Todo List.", action="store_true")
    parser.add_argument("-c", "--complete", type=int, help="Mark a task (by ID) as completed.")
    parser.add_argument("-ic", "--incomplete", type=int, help="Make a task (by ID) as no-longer completed.")
    parser.add_argument("-d", "--delete", type=int, help="Task ID to remove...")
    args = parser.parse_args()
    completed = load_completed()
    todo = load_tasks()

    if len(sys.argv) == 1:
        parser.print_help(sys.stderr)
        sys.exit(1)

    repeat = False
    def repeated():
        global repeat
        repeat = True

    if args.list:
        todo = load_tasks()
        completed = load_completed()
        for task in todo:
            status = "x" if task not in completed else " "
            print(f"[{status}] {todo[todo.index(task)]}")
    elif args.complete:
        todo = load_tasks()
        for task in todo:
            if todo.index(task) == args.complete - 1:
                if task in completed:
                    print(f"Task {args.complete} (\"{task}\") is already completed.")
                    break
                completed.append(task)
                save_completed_list()
                save_todo_list()
                print(f"Task {args.complete} (\"{task}\") marked as complete!")
                break
        else: print("Task not found")
    elif args.incomplete:
        todo = load_tasks()
        for task in todo:
            if todo.index(task) == args.delete - 1:
                if task not in completed:
                    print(f"Task {args.delete} (\"{task}\") is already incomplete.")
                    break
                completed.pop(todo.index(task))
                save_completed_list()
                save_todo_list()
                print(f"Task {args.complete} (\"{task}\") marked as incomplete!")
                break
        else: print("Task not found")
    elif args.delete:
        todo = load_tasks()
        for task in todo:
            if todo.index(task) == args.delete - 1:
                if task in todo:
                    print(f"Task {args.delete} (\"{task}\") removed.")
                completed.pop(todo.index(task))
                save_completed_list()
                save_todo_list()
                print(f"Task {args.complete} (\"{task}\") marked as incomplete!")
                break
        else: print("Task not found")
    if args.task:
        todo = load_tasks()
        todo.append(args.task) if args.task not in todo else repeated()
        print(todo)
        print(f"Task {args.task} added with ID of: {todo.index(args.task) + 1}" if not repeat else f"Task {args.task} already in todo list with an ID of: {todo.index(args.task) + 1}")
        save_todo_list(todo)
        save_completed_list()

if __name__ == "__main__": main()