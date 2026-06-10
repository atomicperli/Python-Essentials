# 2.encapsulation.py
# This script demonstrates Encapsulation, private attributes, and getters/setters.

class BankAccount:
    def __init__(self, owner, starting_balance):
        self.owner = owner               # Public attribute: accessible anywhere
        self._account_type = "Checking"  # Protected attribute: access discouraged outside class
        self.__balance = starting_balance # Private attribute: cannot be accessed directly outside the class

    # Getter method: allows safe, read-only access to private attribute
    def get_balance(self):
        return self.__balance

    # Setter method: allows safe modification with validation checks
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited ${amount}. New balance: ${self.__balance}")
        else:
            print("Error: Deposit amount must be positive!")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew ${amount}. Remaining balance: ${self.__balance}")
        else:
            print("Error: Invalid withdrawal amount or insufficient funds!")


print("--- 1. Testing Public & Private Access ---")
account = BankAccount("Yash", 1000)

print(f"Account Owner (Public): {account.owner}")
print(f"Account Type (Protected): {account._account_type}")

# Attempting to access the private attribute directly will raise an AttributeError!
# Un-comment the line below to show students the crash:
# print(account.__balance)

# Accessing using the getter method:
print(f"Account Balance (via getter): ${account.get_balance()}")
print()


print("--- 2. Modifying Private Attribute via Setter Methods ---")
# Safe deposits and withdrawals
account.deposit(500)
account.withdraw(200)

# Testing validation guards
account.deposit(-50)   # Invalid deposit
account.withdraw(2000) # Insufficient funds
print(f"Final Balance: ${account.get_balance()}")
print()


print("--- 3. Understanding Name Mangling (Optional/Advanced) ---")
# Python enforces private attributes by renaming them internally as _ClassName__attributeName
# You CAN technically access it like this, but it is highly discouraged!
print(f"Direct access using mangled name: ${account._BankAccount__balance}")
