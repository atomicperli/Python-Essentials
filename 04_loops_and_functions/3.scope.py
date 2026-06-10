# 3.scope.py
# This script demonstrates local vs. global variable scope in Python.

# This variable is in the GLOBAL scope (defined outside any function)
message = "I am global!"

def print_message():
    # This variable is in the LOCAL scope of this function
    local_msg = "I am local!"
    print("Inside print_message():")
    print(f"  local_msg: {local_msg}")
    print(f"  message (global): {message}") # Can read global variables easily

print_message()
print()

# Attempting to access the local variable outside the function causes NameError!
# Un-comment the line below to show students the crash:
# print(local_msg)


print("--- Modifying Global Variables ---")
counter = 0

def increment_bad():
    # If we try to modify a global variable without declaring it 'global',
    # Python treats it as a new local variable and this will cause an UnboundLocalError!
    # Un-comment below to see the error:
    # counter += 1 
    pass

def increment_good():
    global counter # Tell Python we want to modify the global 'counter' variable
    counter += 1
    print(f"Counter inside function: {counter}")

print(f"Counter before function: {counter}")
increment_good()
print(f"Counter after function: {counter}")
