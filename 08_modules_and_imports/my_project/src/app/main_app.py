# main_app.py
# This script demonstrates folder-to-folder imports.
# We want to import math_helper from src/utils/ into src/app/.

import sys
import os

# --- PATH RESOLUTION BLOCK ---
# Without modifying the search path, executing this file directly:
# 'python main_app.py' would fail with ModuleNotFoundError.
# Here we find the parent directory ("src") and append it to Python's search paths:
current_dir = os.path.dirname(os.path.abspath(__file__)) # .../src/app
parent_dir = os.path.dirname(current_dir)                 # .../src
sys.path.append(parent_dir)

# Now Python can see 'utils' as a folder under the parent 'src' folder
from utils.math_helper import add, subtract, multiply
# -----------------------------

print("=========================================")
print("     Dynamic Sibling Folder Import Demo   ")
print("=========================================")

print(f"Current script directory: {current_dir}")
print(f"Added parent directory to sys.path: {parent_dir}\n")

# Use the imported functions
num1 = 20
num2 = 5

print(f"{num1} + {num2} = {add(num1, num2)}")
print(f"{num1} - {num2} = {subtract(num1, num2)}")
print(f"{num1} * {num2} = {multiply(num1, num2)}")

print("=========================================")
