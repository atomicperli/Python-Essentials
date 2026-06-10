# 2.functions.py
# This script covers defining functions, using parameters, return statements, and default values.

print("--- 1. Simple Function ---")
# Defining a basic function that takes no arguments
def greet_student():
    """Prints a simple welcome message."""
    print("Welcome back to Python class!")

# Calling the function
greet_student()
print()


print("--- 2. Functions with Parameters ---")
# A function that accepts arguments
def greet_by_name(name):
    print(f"Hello, {name}! Good luck coding today.")

greet_by_name("Yash")
greet_by_name("Sophia")
print()


print("--- 3. Default Parameter Values ---")
# 'country' has a default value of 'USA' if not provided by the caller
def describe_location(city, country="USA"):
    print(f"{city} is located in {country}.")

describe_location("New York")          # Uses default country
describe_location("Tokyo", "Japan")    # Overrides default country
print()


print("--- 4. Returning Values ---")
# A function that returns a value to the caller
def calculate_area(width, height):
    area = width * height
    return area # Sends the result back

# Capturing the returned value in a variable
room_area = calculate_area(5, 4)
print(f"Room area: {room_area} square meters")

# Direct usage in print
print(f"Kitchen area: {calculate_area(3, 3)} square meters")
print()


print("--- 5. Print vs. Return (Crucial Concept!) ---")
def add_and_print(x, y):
    print(x + y) # Just shows it on screen, returns None

def add_and_return(x, y):
    return x + y # Returns the math value

result_print = add_and_print(5, 5)   # Prints 10, but result_print is None
result_return = add_and_return(5, 5) # Prints nothing, but result_return is 10

print(f"Result from print function: {result_print}")
print(f"Result from return function: {result_return}")
