# variables_and_operators.py
# This script covers variables, dynamic typing, and operators.

# 1. Variables and Data Types
x = 10                  # Integer (int)
pi = 3.14159            # Floating-point number (float)
message = "Python!"     # String (str)
is_awesome = True       # Boolean (bool)

print("--- Data Types ---")
print("x:", x, "type:", type(x))
print("pi:", pi, "type:", type(pi))
print("message:", message, "type:", type(message))
print("is_awesome:", is_awesome, "type:", type(is_awesome))
print()

# 2. Arithmetic Operators
print("--- Arithmetic Operators ---")
a = 15
b = 4

print(f"{a} + {b} = {a + b}")    # Addition
print(f"{a} - {b} = {a - b}")    # Subtraction
print(f"{a} * {b} = {a * b}")    # Multiplication
print(f"{a} / {b} = {a / b}")    # Division (always returns float)
print(f"{a} // {b} = {a // b}")  # Floor Division (discards remainder)
print(f"{a} % {b} = {a % b}")    # Modulo (returns remainder)
print(f"{a} ** {b} = {a ** b}")  # Exponentiation (a raised to power b)
print()

# 3. Comparison Operators (Return True or False)
print("--- Comparison Operators ---")
print(f"{a} == {b} is {a == b}")  # Equal to
print(f"{a} != {b} is {a != b}")  # Not equal to
print(f"{a} > {b} is {a > b}")    # Greater than
print(f"{a} < {b} is {a < b}")    # Less than
print(f"{a} >= 15 is {a >= 15}")  # Greater than or equal to
print()

# 4. Logical Operators (and, or, not)
print("--- Logical Operators ---")
has_coffee = True
is_tired = False

# 'and' requires BOTH to be True
print("has_coffee and is_tired:", has_coffee and is_tired)

# 'or' requires AT LEAST ONE to be True
print("has_coffee or is_tired:", has_coffee or is_tired)

# 'not' reverses the boolean value
print("not has_coffee:", not has_coffee)
