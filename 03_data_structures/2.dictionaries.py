# 2.dictionaries.py
# This script covers dictionary creation, lookups, inserts, modifications, and safe key lookups.

print("--- 1. Dictionary Creation & Access ---")
# Dictionaries use curly braces {} with key: value pairs
student = {
    "name": "Alice",
    "age": 20,
    "courses": ["Math", "CompSci"],
    "gpa": 3.8
}
print(f"Student dict: {student}")

# Accessing values by their keys
print(f"Student's Name: {student['name']}")
print(f"Student's Age: {student['age']}")
print(f"Student's Courses: {student['courses']}")
print()


print("--- 2. Modifying & Adding Keys ---")
# Dictionaries are mutable
# Updating an existing key
student["age"] = 21
print(f"Updated age: {student['age']}")

# Adding a new key-value pair
student["grad_year"] = 2027
print(f"Added graduation year: {student}")

# Deleting a key
del student["gpa"]
print(f"After deleting 'gpa': {student}")
print()


print("--- 3. Avoiding KeyErrors & Safe Lookup ---")
# Accessing a key that doesn't exist raises a KeyError!
# Un-comment the line below to show students the crash:
# print(student["phone"])

# Safe method 1: checking with 'in' operator
if "phone" in student:
    print(f"Phone number is: {student['phone']}")
else:
    print("Phone number is NOT in the student record.")

# Safe method 2 (Best practice): Using the .get() method
# If the key doesn't exist, .get() returns None (or a default value) instead of crashing!
phone = student.get("phone")
print(f"Phone number (.get()): {phone}")

email = student.get("email", "no-email@school.edu")
print(f"Email (.get() with default): {email}")
print()


print("--- 4. Accessing Keys, Values, and Items ---")
# Getting lists of keys, values, and tuples of items
print(f"All keys: {list(student.keys())}")
print(f"All values: {list(student.values())}")
print(f"All key-value pairs (items): {list(student.items())}")
