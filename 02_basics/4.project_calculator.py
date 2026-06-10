# 4.project_calculator.py
# Hands-on Project: Terminal Calculator
# This script brings together input, type casting, conditions, and operators.

print("====================================")
print("     Simple Python Calculator       ")
print("====================================")

# 1. Get numbers from user and convert them to floats
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# 2. Get the operation
print("\nChoose an operation:")
print("  + : Addition")
print("  - : Subtraction")
print("  * : Multiplication")
print("  / : Division")
operation = input("Enter operator (+, -, *, /): ")

# 3. Calculate and display output using conditional statements
if operation == "+":
    result = num1 + num2
    print(f"\nResult: {num1} + {num2} = {result}")

elif operation == "-":
    result = num1 - num2
    print(f"\nResult: {num1} - {num2} = {result}")

elif operation == "*":
    result = num1 * num2
    print(f"\nResult: {num1} * {num2} = {result}")

elif operation == "/":
    # Prevent division by zero crash!
    if num2 == 0:
        print("\nError: Cannot divide by zero!")
    else:
        result = num1 / num2
        print(f"\nResult: {num1} / {num2} = {result}")

else:
    print("\nError: Invalid operator entered!")

print("\n====================================")
