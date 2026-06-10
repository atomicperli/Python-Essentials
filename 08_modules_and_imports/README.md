# Module 8: Modules, Packages & Imports 📦

This folder contains the teaching resources and project structure for **Module 8: Modules, Packages & Folder Imports**.

As a tutor, you can use these materials to teach code organization across multiple files and folders, how Python searches for code, and how to resolve the infamous `ModuleNotFoundError` when importing between siblings or subfolders.

---

## 📅 Folder Contents
*   [README.md](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/08_modules_and_imports/README.md) — This teaching guide.
*   `my_project/` — The hands-on project directory:
    *   `src/utils/__init__.py` — Marks `utils` as a package.
    *   [src/utils/math_helper.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/08_modules_and_imports/my_project/src/utils/math_helper.py) — Module containing helper math functions.
    *   [src/app/main_app.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/08_modules_and_imports/my_project/src/app/main_app.py) — Script that imports from the `utils` package in a sibling folder.

---

## 💡 Key Teaching Concepts

### 1. Modules vs. Packages
*   **Module:** A single Python file (e.g., `math_helper.py`) containing code you want to reuse.
*   **Package:** A folder containing multiple Python files and (historically/conventionally) a special file named `__init__.py`. The folder itself acts as a namespace.

### 2. Basic Importing Syntax
*   `import helper` – imports the entire module. You must prefix calls: `helper.my_func()`.
*   `from helper import my_func` – imports a specific function directly.
*   `from helper import *` – imports everything (discouraged as it pollutes the namespace).

### 3. Understanding the Python Search Path (`sys.path`)
*   When you run `python main_app.py`, Python adds the folder containing `main_app.py` to its search path (`sys.path[0]`).
*   It does **NOT** add sibling directories or the project root directory!
*   Therefore, trying to run `from utils.math_helper import add` inside `main_app.py` directly will fail with `ModuleNotFoundError` if you run it from within the `src/app/` folder.

### 4. How to Resolve Folder-to-Folder Imports (The 3 Ways)
Teach students these three common developer techniques to resolve this import error:

#### Method A: Setting the `PYTHONPATH` Environment Variable (Cleanest Production Way)
By running the app from the project root directory and specifying the root in the `PYTHONPATH`, Python can locate sibling packages.
*   **On macOS/Linux:**
    ```bash
    cd 08_modules_and_imports/my_project
    PYTHONPATH=. python3 src/app/main_app.py
    ```
*   **On Windows (Command Prompt):**
    ```cmd
    cd 08_modules_and_imports\my_project
    set PYTHONPATH=.
    python src\app\main_app.py
    ```

#### Method B: Executing as a Runnable Module with the `-m` flag
Instead of running the file directly, run it as a module from the root directory:
```bash
cd 08_modules_and_imports/my_project
python3 -m src.app.main_app
```
*(Notice the dots instead of slashes, and no `.py` extension at the end!)*

#### Method C: Dynamically Appending to `sys.path` (The Scripting Way)
You can temporarily modify the system search path within your script before doing the imports.
```python
import sys
import os
# Find the project root and add it to python search paths
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from utils.math_helper import add
```
*(Show students this code inside `main_app.py`)*
