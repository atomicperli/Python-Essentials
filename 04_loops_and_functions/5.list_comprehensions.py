# 5.list_comprehensions.py
# This script covers list comprehensions, a concise way to create lists in Python.

print("--- 1. Traditional Loop vs. List Comprehension ---")
# Traditional way: Create an empty list, loop, append
squares_traditional = []
for x in range(5):
    squares_traditional.append(x ** 2)
print(f"Traditional: {squares_traditional}")

# List Comprehension way: [expression for item in iterable]
squares_comprehension = [x ** 2 for x in range(5)]
print(f"Comprehension: {squares_comprehension}")
print()


print("--- 2. Filtering with 'if' Condition ---")
# Syntax: [expression for item in iterable if condition]
# Traditionally:
evens_traditional = []
for x in range(10):
    if x % 2 == 0:
        evens_traditional.append(x)
print(f"Evens (Traditional): {evens_traditional}")

# Comprehension:
evens_comprehension = [x for x in range(10) if x % 2 == 0]
print(f"Evens (Comprehension): {evens_comprehension}")
print()


print("--- 3. Using If/Else inside Comprehensions ---")
# Syntax: [expression_if_true if condition else expression_if_false for item in iterable]
# Label numbers as 'even' or 'odd'
labels = ["even" if x % 2 == 0 else "odd" for x in range(6)]
print(f"Even/Odd Labels: {labels}")
print()


print("--- 4. String Manipulations ---")
names = ["alice", "bob", "charlie"]
# Convert all names to uppercase
uppercase_names = [name.upper() for name in names]
print(f"Original: {names}")
print(f"Uppercase: {uppercase_names}")
print()


print("--- 5. Practical Example: Length of Words ---")
words = ["Python", "is", "awesome", "to", "learn"]
# Create a list of lengths of each word
word_lengths = [len(word) for word in words]
print(f"Words: {words}")
print(f"Word Lengths: {word_lengths}")
