# task_manager.py
# Terminal Task Manager Application
# Consolidates variables, data structures, loops, functions, and inputs.

# 1. Helper Functions
def show_menu():
    """Prints the action menu for the user."""
    print("\n--- Task Manager Menu ---")
    print("1. View Tasks")
    print("2. Add a Task")
    print("3. Complete a Task")
    print("4. Exit")


def view_tasks(task_list):
    """
    Displays all tasks in the list.
    Shows [✅] for completed tasks and [ ] for incomplete ones.
    """
    print("\n--- Your Tasks ---")
    if not task_list:
        print("No tasks found! Try adding one first.")
        return
        
    for index, task in enumerate(task_list, start=1):
        status_icon = "✅" if task["completed"] else "❌"
        print(f"{index}. [{status_icon}] {task['title']}")


def add_task(task_list):
    """Prompts user to type a task and appends it to the list."""
    task_title = input("\nEnter task description: ").strip()
    if not task_title:
        print("Error: Task description cannot be empty!")
        return

    # Create task dictionary
    new_task = {
        "title": task_title,
        "completed": False
    }
    
    # Append to the task list
    task_list.append(new_task)
    print(f"Success: '{task_title}' has been added!")


def complete_task(task_list):
    """
    Prompts the user for a task index number, validates it,
    and changes its completed state to True.
    """
    if not task_list:
        print("\nNo tasks to complete!")
        return

    # Show tasks first so they know which number to choose
    view_tasks(task_list)
    
    task_num_str = input("\nEnter the task number to complete: ").strip()
    
    # Input validation: Check if input is a digit
    if not task_num_str.isdigit():
        print("Error: Please enter a valid number.")
        return
        
    task_index = int(task_num_str) - 1 # Convert 1-based user index to 0-based index
    
    # Input validation: Check if index is within list bounds
    if 0 <= task_index < len(task_list):
        task_list[task_index]["completed"] = True
        print(f"Success: Task '{task_list[task_index]['title']}' marked complete!")
    else:
        print("Error: Task number out of range.")


# 2. Main Program Entry Point
def main():
    # In-memory storage: list of dictionaries
    tasks = [
        {"title": "Learn basic Python data structures", "completed": True},
        {"title": "Build a command line task manager", "completed": False}
    ]
    
    print("=========================================")
    print("      Welcome to Terminal Task Manager   ")
    print("=========================================")
    
    while True:
        show_menu()
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            print("\nThank you for using Task Manager. Goodbye!")
            break
        else:
            print("\nInvalid option! Please enter a number between 1 and 4.")


# Run the program
if __name__ == "__main__":
    main()
