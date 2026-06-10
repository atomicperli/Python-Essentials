# Module 3: Data Structures 🗂️

This folder contains the teaching resources and reference scripts for **Module 3: Data Structures**. 

As a tutor, you can use these materials to teach the four built-in Python data structures: Lists, Dictionaries, Tuples, and Sets, followed by a hands-on project to create a Student Contact Directory.

---

## 📅 Folder Contents
*   [README.md](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/03_data_structures/README.md) — This teaching guide.
*   [1.lists.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/03_data_structures/1.lists.py) — Exercises and examples of list creation, slicing, indexing, and methods.
*   [2.dictionaries.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/03_data_structures/2.dictionaries.py) — Explaining key-value mapping, lookups, inserts, and dictionary methods.
*   [3.tuples_and_sets.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/03_data_structures/3.tuples_and_sets.py) — A quick overview of immutable tuples and unique/unordered sets.
*   [4.project_student_directory.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/03_data_structures/4.project_student_directory.py) — The hands-on project: Student Contact Directory.

---

## 💡 Key Teaching Concepts

### 1. Lists (Ordered & Mutable)
*   **Ordered:** Elements have a fixed position starting at index `0`. Negative indexing starts at `-1` from the end.
*   **Mutable:** We can modify elements, add elements (`append`, `insert`), and remove elements (`pop`, `remove`).
*   **Slicing:** Teach the `list[start:stop:step]` syntax. Explain that `stop` is exclusive.

### 2. Dictionaries (Key-Value Pairs, Unordered, Mutable)
*   **Mappings:** Keys must be unique and immutable (like strings/numbers), values can be anything.
*   **Lookups:** Fast retrieval using `dict[key]`. Avoid errors by showing the `dict.get(key, default)` method.
*   **Updates:** Adding or changing elements is done via `dict[key] = value`.

### 3. Tuples (Ordered & Immutable)
*   Represented with parentheses `()`.
*   **Key Concept:** Cannot be changed once created (no append/pop/assignment). Used for data that *should not* change (like coordinates or configuration).

### 4. Sets (Unordered, Unique & Mutable)
*   Represented with curly braces `{}` containing single values (not key-value pairs).
*   **Key Concept:** No duplicate values allowed. Excellent for membership testing (`in` operator) and removing duplicates from a list.

---

## 🚀 Hands-On Project: Student Contact Directory

Have students implement `4.project_student_directory.py`. This project brings together:
1. Storing student details using a list of dictionaries (where each dictionary represents a student's contact details: Name, Email, and Phone).
2. Allowing the user to view all students, add a new student, check if a student exists, and exit.
*(Note: Since we haven't officially covered loops yet, the directory script will perform basic actions step-by-step or run a simple mock loop, or we can use a basic `while` loop with explanation to keep it interactive. A simple loop is standard here, and we can explain it briefly ahead of Module 4).*
