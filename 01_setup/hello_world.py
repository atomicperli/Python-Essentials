# hello_world.py
# This is a comment. Any line starting with a '#' is ignored by Python.
# Comments are used to explain code to humans reading the file.

# The print() function displays text or numbers to the terminal window.
print("Hello, World!")

# You can use double quotes "" or single quotes '' for text (called strings).
print('Welcome to Python programming!')

# You can also print numbers and basic math operations.
print(42)
print(10 + 5)
print("10 + 5")  # Notice the difference: this prints the literal text, not the math result!
print('Hello', 'Good Morning')

# Using sep and end parameters
print('Hello', 'Good Morning', 'How are you?', sep=' ', end=' ')
print('How are you?', end=' ')

# Formatting Strings (Inserting variables into text)
name = "Yash"
age = 25

# 1. f-Strings (Modern & Recommended)
# Put an 'f' before the start of the string, and place variables inside curly braces {}
print(f"Hello, good morning {name}! You are {age} years old.")

# 2. The .format() method (Older, but still common)
# Uses {} as placeholders, then passes variables in order into .format()
print("Hello, good morning {}! You are {} years old.".format(name, age))

# 3. %-formatting (Legacy / C-style)
# Uses %s for strings, %d for numbers, and % at the end
print("Hello, good morning %s! You are %d years old." % (name, age))


