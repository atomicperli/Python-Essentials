# Module 5: Project 1 — Terminal Task Manager 📝

This folder contains the teaching guide and the complete reference solution for the first hands-on application: **Terminal Task Manager**.

As a tutor, you can use this project to assess students' understanding of everything taught so far (Variables, User Input, Conditionals, Data Structures, Loops, and Functions).

---

## 📅 Folder Contents
*   [README.md](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/05_task_manager_project/README.md) — This teaching guide.
*   [task_manager.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/05_task_manager_project/task_manager.py) — The complete, runnable command-line task manager application.

---

## 💡 Key Assessment Concepts

This project is a consolidation milestone. Make sure students understand how the following concepts are applied:

1.  **Lists of Dictionaries:** 
    *   Tasks are stored in a list: `tasks = [...]`.
    *   Each task is a dictionary: `{"title": "Read a book", "completed": False}`.
    *   Explain how to access fields (e.g., `tasks[0]["title"]` or `tasks[i]["completed"]`).
2.  **While Loop & Sentinel Values:**
    *   A `while True` loop keeps the application running.
    *   The loop only terminates when the user chooses the exit option (option `4`), which triggers a `break`.
3.  **User Input & Validation:**
    *   Prompting the user for their menu choice.
    *   Ensuring the program doesn't crash if they enter an invalid option, using `else:` blocks.
    *   Casting indices (e.g., converting task number string input to `int`).
4.  **Helper Functions (Modularization):**
    *   Breaking the code into readable functions:
        *   `show_menu()`: Prints the menu options.
        *   `view_tasks(task_list)`: Displays tasks formatted with their status [✅] or [❌].
        *   `add_task(task_list)`: Appends a new task dictionary to the list.
        *   `complete_task(task_list)`: Marks a specific task as completed.

---

## 🚀 How to Teach this Project

1.  **Introduce the Goal:** Show them the running demo of the task manager. Walk through adding tasks, listing them, checking them off, and exiting.
2.  **Provide the Structure (Optional):** If students are struggling, write the function stubs (empty functions with `pass`) and the main menu loop, and ask them to fill in the code blocks.
3.  **Build Step-by-Step:**
    *   Step 1: Build the data structure and `show_menu()`.
    *   Step 2: Implement adding tasks (`add_task()`) and verify it by listing them.
    *   Step 3: Implement `view_tasks()` to format task printouts with markers.
    *   Step 4: Implement marking tasks complete (`complete_task()`) with bounds-checking.
