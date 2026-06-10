# 3.conditionals.py
# This script covers conditional flow, user input, and type casting.

print("--- Checking Age Limit ---")

# Step 1: Get user input
# Remind students: input() always returns text (a string), e.g. "18".
age_string = input("Enter your age: ")

# Step 2: Convert input to an integer (Type Casting)
# If we do not cast, the comparison 'age >= 18' will cause a TypeError!
age = int(age_string)

# Step 3: Check conditions
if age >= 21:
    print("You can enter and you are of legal drinking age.")
elif age >= 18:
    print("You can enter, but you are not allowed to drink.")
else:
    print("You are too young. Entry denied!")

# Step 4: Short-circuiting and boolean conditional check
is_member = input("Are you a VIP member? (yes/no): ").lower() == "yes"

if is_member or age >= 18:
    print("Access Granted (Either VIP or of age).")
else:
    print("Access Denied.")
