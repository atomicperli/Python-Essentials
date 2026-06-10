# 2.json_basics.py
# This script covers parsing JSON strings and reading/writing JSON files.

import json

# Python Dictionary
student_dict = {
    "name": "Alice",
    "gpa": 3.9,
    "graduated": False,
    "courses": ["Physics", "Calculus"]
}

print("--- 1. Python Dictionary to JSON String (Serialization) ---")
# json.dumps() converts a dictionary to a JSON formatted string
# indent=4 formats the string with nice spacing for human readability
json_string = json.dumps(student_dict, indent=4)
print(f"JSON String type: {type(json_string)}")
print(json_string)
print()


print("--- 2. JSON String back to Python Dictionary (Deserialization) ---")
# json.loads() parses a JSON string back into a Python Dictionary
parsed_dict = json.loads(json_string)
print(f"Parsed Dict type: {type(parsed_dict)}")
print(f"Name: {parsed_dict['name']}")
print(f"GPA: {parsed_dict['gpa']}")
print(f"First Course: {parsed_dict['courses'][0]}")
print()


print("--- 3. Writing JSON Data to a File ---")
json_file = "student.json"
# json.dump() writes dictionary directly to a file
with open(json_file, "w") as file:
    json.dump(student_dict, file, indent=4)
print(f"Successfully wrote data to '{json_file}'.")
print()


print("--- 4. Reading JSON Data from a File ---")
# json.load() reads JSON data directly from a file and returns a dictionary
with open(json_file, "r") as file:
    data_from_file = json.load(file)
    print(f"Data read from file: {data_from_file}")
    print(f"Graduated?: {data_from_file['graduated']}")
print()


# Clean up local JSON file
import os
if os.path.exists(json_file):
    os.remove(json_file)
