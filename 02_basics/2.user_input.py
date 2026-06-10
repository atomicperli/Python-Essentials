# 2.user_input.py
# This script covers the input() function, its default string behavior, and type casting.

print("--- 1. Basic User Input ---")
# Prompting the user for their name
name = input("Enter your name: ")
print(f"Hello, {name}! Nice to meet you.")
print(f"Type of name: {type(name)}") # Notice it is <class 'str'>
print()


print("--- 2. The String Concatenation Trap ---")
# Prompting for numbers
num1_str = input("Enter a number: ")
num2_str = input("Enter another number: ")

# By default, input() returns strings. Adding them concatenates them!
# Example: If you type '5' and '10', it prints '510' instead of '15'.
concat_result = num1_str + num2_str
print(f"Concatenated (String addition): '{num1_str}' + '{num2_str}' = '{concat_result}'")
print()


print("--- 3. Type Casting (The Solution) ---")
# To do math, we must convert (cast) the string inputs to numbers:
# - int() converts to integer (whole number)
# - float() converts to float (decimal number)

# Convert string inputs to integers
num1_int = int(num1_str)
num2_int = int(num2_str)

math_result = num1_int + num2_int
print(f"Math addition (Integers): {num1_int} + {num2_int} = {math_result}")

# Example of Float casting
height = float(input("Enter your height in meters (e.g., 1.75): "))
print(f"Your height is {height} meters. In centimeters, that is {height * 100} cm.")
