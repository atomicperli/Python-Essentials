# Module 9: Object-Oriented Programming (OOP) 🏛️

This folder contains the teaching resources and scripts for **Module 9: Object-Oriented Programming**.

As a tutor, you can use these materials to teach the four pillars of OOP (specifically focusing on classes, encapsulation, inheritance, and polymorphism) in Python, culminating in a Bank Account modeling project.

---

## 📅 Folder Contents
*   [README.md](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/09_oop/README.md) — This teaching guide.
*   [1.class_basics.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/09_oop/1.class_basics.py) — Introduction to Classes, Objects, the `__init__` constructor, and the `self` keyword.
*   [2.encapsulation.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/09_oop/2.encapsulation.py) — Showing how to hide data using private properties (`_` and `__`).
*   [3.inheritance_and_polymorphism.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/09_oop/3.inheritance_and_polymorphism.py) — Demonstrating class inheritance and method overriding.
*   [4.project_bank_system.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/09_oop/4.project_bank_system.py) — Hands-on Project: A complete ATM/Banking simulation using multiple classes.

---

## 💡 Key Teaching Concepts

### 1. Classes vs. Objects (Instances)
*   **Class:** A blueprint or schema for creating objects (e.g., class `Dog` defines what properties and actions a dog has).
*   **Object:** An instance of that class (e.g., `my_dog` with properties Name="Buddy", Age=3).

### 2. The Constructor (`__init__`) and `self`
*   `__init__` is a special method that runs automatically when you create a new instance of a class.
*   `self` represents the specific object instance currently being created or operated on. Explain that every instance method must have `self` as its first parameter!

### 3. Encapsulation (Information Hiding)
*   Keeping an object's internal state safe from direct manipulation by external code.
*   **Naming Conventions in Python:**
    *   No prefix (e.g., `balance`): Public, accessible anywhere.
    *   Single underscore (e.g., `_balance`): Protected (a warning indicator to other programmers not to touch it directly).
    *   Double underscore (e.g., `__balance`): Private (triggers **Name Mangling**, meaning Python changes its internal name so it cannot be accessed directly as `.` `__balance`). Show getters and setters!

### 4. Inheritance
*   Allows a new class (child/subclass) to inherit attributes and methods from an existing class (parent/superclass).
*   Promotes code reuse. Syntax: `class ChildClass(ParentClass):`.
*   Explain `super().__init__(...)` to call the parent class constructor.

### 5. Polymorphism
*   The ability for different classes to have methods with the same name but different implementations.
*   For example, overriding a method in the child class (e.g. `SavingsAccount` has a different `withdraw()` method than the parent `Account` class).
