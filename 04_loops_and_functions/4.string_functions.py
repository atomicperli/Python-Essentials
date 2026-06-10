# 4.string_functions.py
# This script covers common built-in Python string methods/functions.

text = "  Python Programming is Awesome!  "

print("--- 1. Case Conversions ---")
print(f"Original: '{text}'")
print(f"Lower Case: '{text.lower()}'")
print(f"Upper Case: '{text.upper()}'")
print(f"Title Case: '{text.title()}'")      # Capitalizes first letter of each word
print(f"Capitalize: '{text.capitalize()}'")  # Capitalizes only the first letter of the string
print()


print("--- 2. Trimming Whitespace ---")
# Strip removes leading and trailing spaces (very useful for cleaning user input!)
print(f"Strip: '{text.strip()}'")
print(f"Left Strip: '{text.lstrip()}'")
print(f"Right Strip: '{text.rstrip()}'")
print()


print("--- 3. Search and Replace ---")
clean_text = text.strip()
print(f"Clean text: '{clean_text}'")

# Checking if string contains a substring (using 'in' or .find())
print(f"Does it contain 'Programming'?: {'Programming' in clean_text}")
print(f"Index of 'Programming': {clean_text.find('Programming')}") # Returns starting index
print(f"Index of 'Java' (not found): {clean_text.find('Java')}")   # Returns -1 if not found

# Replacing substrings
replaced = clean_text.replace("Awesome", "Fantastic")
print(f"After Replace: '{replaced}'")
print()


print("--- 4. Splitting and Joining ---")
sentence = "apple,banana,cherry,date"

# .split(delimiter) converts a string into a list of strings
fruits_list = sentence.split(",")
print(f"String split by ',': {fruits_list}")

# .join(iterable) joins a list of strings back into a single string using a connector
separator = " & "
joined_sentence = separator.join(fruits_list)
print(f"Joined list: {joined_sentence}")
print()


print("--- 5. String Classifications (True/False checks) ---")
# Checking string properties (returns True/False)
print(f"'12345'.isdigit(): {'12345'.isdigit()}")         # True (only digits)
print(f"'Python'.isalpha(): {'Python'.isalpha()}")         # True (only letters)
print(f"'Python3'.isalnum(): {'Python3'.isalnum()}")       # True (letters/numbers)
print(f"clean_text.startswith('Py'): {clean_text.startswith('Py')}") # True
print(f"clean_text.endswith('!'): {clean_text.endswith('!')}")     # True
