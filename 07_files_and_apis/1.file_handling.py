# 1.file_handling.py
# This script covers reading, writing, and appending text files using the context manager.

# File path definition
filename = "students.txt"

print("--- 1. Writing to a File ---")
# Opening in 'w' mode (Write). Warning: This overwrites any existing file!
# The 'with' statement ensures the file is closed automatically.
with open(filename, "w") as file:
    file.write("Alice - Math\n")
    file.write("Bob - Science\n")
print(f"File '{filename}' created and written successfully.")
print()


print("--- 2. Reading from a File ---")
# Opening in 'r' mode (Read)
with open(filename, "r") as file:
    content = file.read() # Reads the entire file as a single string
    print("File Content:")
    print(content)
print()


print("--- 3. Appending to a File ---")
# Opening in 'a' mode (Append) - adds to the end of the file instead of overwriting
with open(filename, "a") as file:
    file.write("Charlie - History\n")
print(f"Added Charlie to '{filename}' using append mode.")
print()


print("--- 4. Reading Line-by-Line ---")
# Iterating through lines is better for large files to save memory
with open(filename, "r") as file:
    print("Reading line-by-line using a loop:")
    for line in file:
        # strip() removes the newline character '\n' from the end of each line
        print(f"Student entry: {line.strip()}")
print()


print("--- 5. Clean up ---")
# Clean up: delete file so directory stays tidy (optional, shown for completeness)
import os
if os.path.exists(filename):
    os.remove(filename)
    print(f"Deleted '{filename}' successfully.")
