# Module 2: Core Python Basics 🧱

This folder contains the teaching resources and reference scripts for **Module 2: Core Python Basics**. 

As a tutor, you can use these materials to teach variables, operators, conditional execution, and type casting, ending with a simple interactive calculator.

---

## 📅 Folder Contents
*   [README.md](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/02_basics/README.md) — This teaching guide.
*   [1.variables_and_operators.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/02_basics/1.variables_and_operators.py) — Variable declarations, dynamic types, and operators.
*   [2.user_input.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/02_basics/2.user_input.py) — Specifically focused on `input()`, string concatenation trap, and type casting.
*   [3.conditionals.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/02_basics/3.conditionals.py) — Examples of conditional checks (`if-elif-else`) and Boolean logic.
*   [4.project_calculator.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/02_basics/4.project_calculator.py) — The hands-on project: terminal calculator.


---

## 💡 Key Teaching Concepts

### 1. Variables & Dynamically Typed Data Types
*   Explain that a **variable** is like a labeled storage box. We assign values to variables using the `=` operator.
*   Python is **dynamically typed**, meaning we do not need to declare the variable type explicitly. Python determines it automatically.
*   Show students the `type()` function to inspect a variable's data type.
*   **Key Types to Teach:**
    *   `int`: Integers (e.g., `10`, `-5`)
    *   `float`: Decimals (e.g., `3.14`, `0.0`)
    *   `str`: Text (e.g., `"Hello"`, `'Python'`)
    *   `bool`: True/False values (`True`, `False` — *remind them of capitalization!*)

### 2. Operators
*   **Arithmetic:** `+`, `-`, `*`, `/`. Emphasize that division `/` always returns a `float`. Introduce `//` for integer division (floored) and `%` for modulo (remainder).
*   **Comparison:** `==` (is equal to), `!=` (not equal to), `<`, `>`, `<=`, `>=`. Emphasize that these always return a `bool`.
*   **Logical:** `and` (both must be True), `or` (at least one must be True), `not` (reverses a boolean).

### 3. User Input & Type Casting
*   The `input("Prompt")` function waits for the user to type something and press Enter.
*   > [!IMPORTANT]
    > **Crucial Concept:** `input()` always returns a string (`str`). If you want to do math with a user's input, you *must* cast it to an `int` or `float` using `int(input(...))` or `float(input(...))`. Explain this common bug!

### 4. Conditional Control Flow (`if-elif-else`)
*   Explain how Python uses **indentation** (usually 4 spaces) to define code blocks instead of curly braces `{}` like in other languages.
*   Teach the structure:
    ```python
    if condition1:
        # runs if condition1 is True
    elif condition2:
        # runs if condition1 is False and condition2 is True
    else:
        # runs if all conditions above are False
    ```

---

## 🚀 Hands-On Project: The Command-Line Calculator

Have students implement `4.project_calculator.py`. This project brings all the concepts together:
1. It prompts the user for two numbers.
2. It casts the inputs from `str` to `float`.
3. It asks the user to choose an operation (`+`, `-`, `*`, `/`).
4. It performs conditional logic to execute the chosen operation and prints the result.
5. It handles edge cases (like division by zero).
