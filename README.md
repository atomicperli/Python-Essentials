# Python Essentials: From Zero to API Hero 🐍

Welcome to the **Python Essentials** course! This curriculum is designed for beginners to go from absolute zero to building practical scripts, managing environments, and interacting with web APIs using Python.

---

## 📅 Course Curriculum Overview

The course is divided into **10 structured modules**, progressing logically from installation to professional development practices like virtual environments, importing across directories, object-oriented programming, and third-party packages.

```mermaid
graph TD
    M1[Module 1: Setup & REPL] --> M2[Module 2: Variables & Control Flow]
    M2 --> M3[Module 3: Data Structures]
    M3 --> M4[Module 4: Loops & Functions]
    M4 --> M5[Module 5: Hands-on Project 1]
    M5 --> M6[Module 6: Virtual Env & pip]
    M6 --> M7[Module 7: Files & Requests API]
    M7 --> M8[Module 8: Imports & Folder Structure]
    M8 --> M9[Module 9: Object-Oriented Programming]
    M9 --> M10[Module 10: Capstone API Project]
```

---

### 📂 Module 1: Introduction & Environment Setup
*Get your machine ready, write your first line of code, and understand how Python executes.*
*   **Concepts Covered:**
    *   What is Python and why learn it?
    *   Installing Python on your OS (see [INSTALLATION.md](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/INSTALLATION.md))
    *   The Interactive Shell (REPL) vs. running `.py` files
    *   Setting up Visual Studio Code (VS Code) and the Python Extension
    *   Writing and running `hello_world.py`
*   **Hands-on Practice:** Run your first script and print a message to the console.

### 📂 Module 2: Core Python Basics
*Learn the building blocks of the language: storing data and making decisions.*
*   **Concepts Covered:**
    *   Variables and basic data types: Integers (`int`), Floats (`float`), Strings (`str`), Booleans (`bool`)
    *   Basic operators: Arithmetic (`+`, `-`, `*`, `/`, `//`, `%`), Comparison (`==`, `!=`, `<`, `>`), Logical (`and`, `or`, `not`)
    *   Conditional statements: `if`, `elif`, `else`
    *   Getting user input with `input()` and printing formatted output using f-strings
*   **Hands-on Practice:** Build a simple calculator that performs math based on user input.

### 📂 Module 3: Data Structures
*Learn how to store, organize, and manipulate collections of data.*
*   **Concepts Covered:**
    *   **Lists:** Creation, indexing, slicing, and common methods (`append`, `remove`, `pop`, `sort`)
    *   **Dictionaries:** Key-value pairs, accessing and modifying values, checking key existence
    *   **Tuples & Sets (Quick Intro):** Immutable sequences and unique collections
*   **Hands-on Practice:** Create a student contact directory program.

### 📂 Module 4: Control Loops & Functions
*Avoid repeating yourself. Automate tasks and write reusable blocks of code.*
*   **Concepts Covered:**
    *   Loops: `for` loops (iterating over lists/dictionaries, using `range()`) and `while` loops
    *   Functions: Defining (`def`), calling, parameter passing, and return values
    *   Variable scope: Local vs. global variables
*   **Hands-on Practice:** Write a script that checks a list of numbers and filters only prime numbers.

### 📂 Module 5: Project 1 — Terminal Task Manager
*Consolidate your knowledge from Modules 1-4 by building a command-line application.*
*   **Project Features:**
    *   Display a menu (Add Task, View Tasks, Complete Task, Exit)
    *   Store tasks in memory using lists and dictionaries
    *   Validate user inputs and keep the program running in a loop until they choose to exit

### 📂 Module 6: Package Management & Virtual Environments
*Learn how real developers manage project dependencies and keep their systems clean.*
*   **Concepts Covered:**
    *   Why do we need virtual environments? (Avoiding global package dependency conflicts)
    *   Creating a virtual environment (`venv`)
    *   Activating and deactivating the environment on Windows vs. macOS
    *   Introduction to `pip` (Python package manager)
    *   Generating and installing from a `requirements.txt` file (`pip freeze`, `pip install -r`)
*   **Hands-on Practice:** Create, activate a virtual environment, and install a package.

### 📂 Module 7: Files, JSON & The `requests` Package
*Interact with the outside world by reading files and calling web APIs.*
*   **Concepts Covered:**
    *   Reading and writing text files using the `with open(...)` context manager
    *   Introduction to Web APIs, HTTP methods (GET, POST), and JSON format
    *   Installing the `requests` library in your virtual environment
    *   Making GET requests to fetch data and parsing JSON responses
    *   Handling API status codes and basic error checking (`response.status_code`, `try-except`)
*   **Hands-on Practice:** Call a public, authentication-free API (like JSONPlaceholder) to fetch dummy user profiles.

### 📂 Module 8: Modules, Packages & Folder Imports
*Organize your code professionally across multiple directories and share code between modules.*
*   **Concepts Covered:**
    *   What is a Module vs. a Package?
    *   Importing local code: `import helper` and `from helper import my_func`
    *   Directory structures: Importing from a subfolder (e.g., `from utils.math import add`)
    *   Folder-to-Folder Imports: Importing from a sibling folder, parent directory, or nested directories
    *   Understanding the Python search path (`sys.path`) and environment variables (`PYTHONPATH`)
    *   `__init__.py` files: What they do and when you need them
*   **Hands-on Practice:** Structure a project with a source folder (`src/`) containing a subfolder for calculations (`src/utils/`) and another for the main app (`src/app/`), then successfully import and run a helper function from one inside the other.

### 📂 Module 9: Object-Oriented Programming (OOP)
*Write clean, organized, and reusable code by modeling real-world objects using Classes.*
*   **Concepts Covered:**
    *   The OOP paradigm: What are Classes and Objects (Instances)?
    *   Creating a class, properties (attributes), and behaviors (methods)
    *   The `__init__` constructor and the meaning of `self`
    *   Encapsulation: Restricting direct access using public vs. private variables (`_` and `__` prefix)
    *   Inheritance: Creating sub-classes to reuse parent class code
    *   Polymorphism: Overriding methods in child classes for unique behaviors
*   **Hands-on Practice:** Design a bank account system with an `Account` base class and a `SavingsAccount` subclass that overrides withdrawal limits and calculates interest.

### 📂 Module 10: Capstone Project — Weather or GitHub User Dashboard
*Build a complete script that leverages everything you've learned to pull live, real-world data.*
*   **Project Features:**
    *   Fetch real-time data from a public API (e.g., GitHub API or OpenWeather API)
    *   Save the retrieved results into a local text or JSON file
    *   Present the data in a clean, user-friendly terminal report
    *   Handle potential errors (network issues, invalid search term, API down)

---

## 🚀 How to Get Started

1.  **Step 1:** Follow the setup and installation steps in [INSTALLATION.md](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/INSTALLATION.md) to set up Python on your machine.
2.  **Step 2:** Choose a module to begin, and create a corresponding directory to hold the scripts (e.g., `01_setup/`, `02_basics/`, etc.).
3.  **Step 3:** Open terminal, activate your virtual environment (when you reach Module 6), and write code!

# Python-Essentials
