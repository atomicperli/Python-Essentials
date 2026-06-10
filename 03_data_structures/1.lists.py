# 1.lists.py
# This script covers list creation, indexing, slicing, and common list methods.

print("--- 1. List Creation & Indexing ---")
# Lists are created using square brackets []
fruits = ["apple", "banana", "cherry", "date"]
print(f"Original list: {fruits}")

# Accessing elements (0-indexed)
print(f"First fruit (index 0): {fruits[0]}")
print(f"Third fruit (index 2): {fruits[2]}")

# Negative indexing (accessing from the end)
print(f"Last fruit (index -1): {fruits[-1]}")
print(f"Second to last (index -2): {fruits[-2]}")
print()


print("--- 2. List Slicing ---")
# Syntax: list[start:stop] -> stop is exclusive (not included)
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(f"Full numbers list: {numbers}")
print(f"Elements from index 2 to 5: {numbers[2:6]}") # [2, 3, 4, 5]
print(f"First 4 elements: {numbers[:4]}")            # [0, 1, 2, 3]
print(f"Elements from index 6 to end: {numbers[6:]}") # [6, 7, 8, 9]
print(f"Every second element (step=2): {numbers[::2]}")# [0, 2, 4, 6, 8]
print(f"Reversed list: {numbers[::-1]}")              # [9, 8, 7, ..., 0]
print()


print("--- 3. Modifying & Modifying Methods ---")
# Lists are mutable (can be changed)
fruits[1] = "blueberry"
print(f"After replacing index 1: {fruits}")

# Adding elements
fruits.append("elderberry") # Adds to the end
print(f"After append('elderberry'): {fruits}")

fruits.insert(2, "fig")     # Inserts at specific index
print(f"After insert(2, 'fig'): {fruits}")

# Removing elements
removed_fruit = fruits.pop() # Removes and returns the last element
print(f"After pop() (removed '{removed_fruit}'): {fruits}")

fruits.remove("cherry")      # Removes first occurrence of a specific value
print(f"After remove('cherry'): {fruits}")
print()


print("--- 4. Helper Utilities ---")
# Checking length, existence, and sorting
print(f"Number of fruits: {len(fruits)}")
print(f"Is 'apple' in fruits?: {'apple' in fruits}")
print(f"Is 'banana' in fruits?: {'banana' in fruits}")

# Sorting
fruits.sort()
print(f"Sorted fruits: {fruits}")

fruits.sort(reverse=True)
print(f"Reversed sorted fruits: {fruits}")
