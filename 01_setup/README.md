# Module 1: Python Setup, Editor, and First Script 🚀

This folder contains the teaching resources and reference guides for **Module 1: Introduction & Environment Setup**. 

As a tutor, you can use this guide to introduce students to code editors, how Python executes code, and how to write/run their very first Python script.

---

## 1. The Interactive Shell (REPL) vs. Running Scripts

Before writing code in an editor, show students how Python can execute code instantly line-by-line using the **REPL** (Read-Eval-Print Loop).

### Teaching Activity:
1. Ask students to open their **Terminal** (macOS) or **Command Prompt/PowerShell** (Windows).
2. Type `python3` (macOS) or `python` (Windows) and press Enter.
3. Show them the prompt changes to `>>>`, indicating they are inside Python.
4. Run these lines live:
   ```python
   >>> print("Hello from the REPL!")
   >>> 5 + 10
   >>> name = "Alice"
   >>> print(name)
   ```
5. Explain that the REPL is great for testing quick ideas, but it does **not save** code. To write programs we can run later, we write them in files ending in `.py`.
6. To exit the REPL, run:
   ```python
   >>> exit()
   ```

---

## 2. Setting Up VS Code for Python

Help students configure Visual Studio Code to write and run Python scripts.

1. **Open the Module Folder:** Open VS Code, go to `File -> Open Folder...` and select this `01_setup` directory.
2. **Install the Python Extension:** 
   * Click on the Extensions icon on the left sidebar (or press `Ctrl+Shift+X` / `Cmd+Shift+X`).
   * Search for `Python` (by Microsoft) and install it.
3. **Select the Interpreter:**
   * Open any `.py` file (like `hello_world.py`).
   * Look at the bottom-right status bar or press `Ctrl+Shift+P` (`Cmd+Shift+P` on Mac) and search for **"Python: Select Interpreter"**.
   * Choose the recommended Python version they just installed.

---

## 3. Writing and Running `hello_world.py`

Have students open or create the `hello_world.py` file.

### How to Run the Script in VS Code:
* **Method 1 (Recommended):** Click the **Play Button** (▶️) in the top-right corner of VS Code. This automatically opens a terminal inside VS Code and executes the file.
* **Method 2 (Manual Terminal):** Open the built-in terminal (`Ctrl+`` or `Cmd+``) and run:
  * On Windows: `python hello_world.py`
  * On macOS: `python3 hello_world.py`

---

## 💡 Key Teaching Points for `hello_world.py`

When explaining the code in `hello_world.py` to students:
* **Comments (`#`):** Explain that Python ignores lines starting with `#`. We use them to make notes for humans.
* **Functions (`print(...)`):** Explain that `print()` is a built-in instruction that displays whatever is inside the parentheses onto the screen.
* **Strings (`"..."` or `'...'`):** Explain that text data must be enclosed in quotes so Python knows it is text and not variables or command instructions.
* **Separators (`sep`) and Ends (`end`):**
  * Explain that `print()` by default adds a space between multiple items and a newline (`\n`) at the end.
  * Demonstrate how to change these defaults using `sep=' '` (separator) and `end=' '` (ending character).
* **String Formatting (Inserting Variables):**
  * **f-Strings (curly braces):** The modern Python way. Prefix the string with `f` and put variables directly in `{}`.
  * **`.format()` method:** Put `{}` as placeholders in the string, and call `.format(var1, var2)`.
  * **`%` formatting:** The classic style (like in C/Java). Use `%s` for text, `%d` for integers, and `% (var1, var2)` at the end.

