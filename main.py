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

todo = load_tasks()
def save_todo_list(todoList=todo):
    with open(TODO_FILE, "w") as file:
        json.dump(todoList, file, indent=2)

parser = argparse.ArgumentParser()
parser.add_argument("task", type=str, nargs="?", help="Task to Add")
args = parser.parse_args()


if len(sys.argv) == 1:
    parser.print_help(sys.stderr)
    sys.exit(1)

repeat = False
def repeated():
    global repeat
    repeat = True

if args.task:   
    todo.append(args.task) if args.task not in todo else repeated()
    print(f"Task {args.task} added with ID of: {todo.index(args.task) + 1}" if not repeat else f"Task {args.task} already in todo list with an ID of: {todo.index(args.task)}")
    save_todo_list()