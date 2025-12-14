# simple_todo.py

todos = []
completed = []

def show_lists_and_menu():
    print("\n=== My Tasks ===")
    if not todos:
        print("No pending tasks!")
    else:
        for i, task in enumerate(todos, 1):
            print(f"{i}. [PENDING] {task}")
    
    print("\n=== Completed ===")
    if not completed:
        print("Nothing completed yet!")
    else:
        for i, task in enumerate(completed, 1):
            print(f"{i}. [DONE] {task}")
    
    print("\n=== Menu ===")
    print("1. Add task")
    print("2. Remove task")
    print("3. Mark task completed")
    print("4. Quit")

def add_task():
    task = input("Enter new task: ")
    todos.append(task)
    print("Task added!")

def remove_task():
    if todos:
        try:
            num = int(input("Enter pending task number to remove: ")) - 1
            if 0 <= num < len(todos):
                removed = todos.pop(num)
                print(f"Removed: {removed}")
            else:
                print("Invalid number!")
        except ValueError:
            print("Enter a number!")
    else:
        print("No pending tasks!")

def mark_completed():
    if todos:
        try:
            num = int(input("Enter task number to mark completed: ")) - 1
            if 0 <= num < len(todos):
                done_task = todos.pop(num)
                completed.append(done_task)
                print(f"Marked as completed: {done_task}")
            else:
                print("Invalid number!")
        except ValueError:
            print("Enter a number!")
    else:
        print("No pending tasks!")

while True:
    show_lists_and_menu()
    choice = input("Choose (1-4): ")
    
    if choice == "1":
        add_task()
    elif choice == "2":
        remove_task()
    elif choice == "3":
        mark_completed()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")

