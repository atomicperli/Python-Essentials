# Module 4: Loops & Functions 🔄

This folder contains teaching resources and reference scripts for **Module 4: Control Loops & Functions**.

As a tutor, you can use these materials to teach repeating blocks of code (loops), modularizing code (functions), and variable scope, ending with a hands-on Prime Number Filter script.

---

## 📅 Folder Contents
*   [README.md](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/04_loops_and_functions/README.md) — This teaching guide.
*   [1.loops.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/04_loops_and_functions/1.loops.py) — Explaining `for` loops, range, index iteration, and `while` loops.
*   [2.functions.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/04_loops_and_functions/2.functions.py) — Defining and calling functions, return values, and default parameters.
*   [3.scope.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/04_loops_and_functions/3.scope.py) — Differentiating local scope from global scope.
*   [4.string_functions.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/04_loops_and_functions/4.string_functions.py) — Explaining case conversion, stripping, split/join, and checks.
*   [5.list_comprehensions.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/04_loops_and_functions/5.list_comprehensions.py) — Explaining concise list generation, filters, and string maps.
*   [6.project_prime_filter.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/04_loops_and_functions/6.project_prime_filter.py) — Hands-on project: Identifying and filtering prime numbers.


---

## 💡 Key Teaching Concepts

### 1. Control Loops (`for` and `while`)
*   **`for` loops:** Used to iterate over a sequence (list, dictionary, tuple, set, or string).
    *   Show how `range(start, stop, step)` generates numbers dynamically.
    *   Show how to iterate over dictionary keys, values, and key-value pairs (`.items()`).
*   **`while` loops:** Repeat as long as a condition is `True`.
    *   Show how `break` exits a loop instantly.
    *   Show how `continue` skips the current iteration and jumps to the next one.
    *   > [!WARNING]
        > **Infinite Loops:** Warn students about infinite loops where the loop condition never becomes `False`. Show them how to cancel execution using `Ctrl + C` in the terminal!

### 2. Functions (`def`)
*   Explain that functions are named blocks of reusable code.
*   **Parameters & Arguments:** Parameters are placeholders in the function definition. Arguments are the actual values passed in when calling it.
*   **Return Values:** Explain that `return` sends a value back to the caller and exits the function. Contrast this with `print()`, which just shows text to the user but returns nothing (`None`).
*   **Default Arguments:** Show how parameters can have default values if not provided.

### 3. Variable Scope
*   **Local Scope:** Variables created inside a function only exist inside that function.
*   **Global Scope:** Variables created in the main script body are accessible anywhere.
*   Demonstrate that modifying a global variable inside a function requires the `global` keyword.

---

## 🚀 Hands-On Project: Prime Number Filter

Have students implement `6.project_prime_filter.py`. This project brings all the concepts together:
1. It uses a function `is_prime(num)` to test if a single number is prime. This contains helper loop logic.
2. It takes a list of input numbers.
3. It loops through the list, calls `is_prime()` on each, and prints out the results.
