# 1.loops.py
# This script covers for loops, the range() function, while loops, and break/continue statements.

print("--- 1. For Loops (Iterating over Lists) ---")
colors = ["red", "green", "blue"]
# We choose a variable name (like 'color') to represent the current item
for color in colors:
    print(f"Color: {color}")
print()


print("--- 2. The range() Function ---")
# range(stop) -> starts at 0, stops before the number
print("range(5):")
for i in range(5):
    print(i, end=" ") # 0 1 2 3 4
print("\n")

# range(start, stop) -> starts at 'start', stops before 'stop'
print("range(2, 7):")
for i in range(2, 7):
    print(i, end=" ") # 2 3 4 5 6
print("\n")

# range(start, stop, step) -> counts by 'step'
print("range(1, 10, 2):")
for i in range(1, 10, 2):
    print(i, end=" ") # 1 3 5 7 9
print("\n\n")


print("--- 3. For Loops over Dictionaries ---")
prices = {"apple": 0.50, "banana": 0.30, "orange": 0.75}

# Iterating over key-value pairs using .items()
for fruit, price in prices.items():
    print(f"An {fruit} costs ${price:.2f}")
print()


print("--- 4. While Loops (Conditional Loop) ---")
count = 1
# This loop runs as long as count is less than or equal to 3
while count <= 3:
    print(f"Count is {count}")
    count += 1 # Critical: without this, we would have an infinite loop!
print()


print("--- 5. Break and Continue ---")
# 'break' exits the loop immediately
print("Loop with break (stops at 5):")
for num in range(1, 10):
    if num == 5:
        break
    print(num, end=" ") # 1 2 3 4
print("\n")

# 'continue' skips the rest of the current iteration
print("Loop with continue (skips even numbers):")
for num in range(1, 6):
    if num % 2 == 0:
        continue
    print(num, end=" ") # 1 3 5
print("\n")


print("--- 6. Iterating using Indices ---")
# Method A: Using range(len(list))
print("Using range(len(colors)):")
for i in range(len(colors)):
    print(f"Index {i}: {colors[i]}")
print()

# Method B: Using enumerate() - The Pythonic way
# enumerate() returns both the index and the item during iteration
print("Using enumerate(colors):")
for index, color in enumerate(colors):
    print(f"Index {index}: {color}")
print()

# Variation: Custom starting index in enumerate()
print("Using enumerate(colors, start=1):")
for position, color in enumerate(colors, start=1):
    print(f"Position {position}: {color}")
print()

