# 4.project_bank_system.py
# Hands-on Project: Bank Account Management System
# Demonstrates OOP pillars: Classes, Encapsulation, Inheritance, and Polymorphism.

# 1. Base Class (Parent Class)
class Account:
    def __init__(self, account_number, owner, balance=0.0):
        self.account_number = account_number
        self.owner = owner
        # Encapsulation: protect balance from direct modification
        self._balance = float(balance)

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            print(f"[Deposit] Success! Added ${amount:.2f} to Account #{self.account_number}.")
        else:
            print("[Deposit] Error: Deposit amount must be positive.")

    def withdraw(self, amount):
        # Basic withdrawal check
        if amount <= 0:
            print("[Withdraw] Error: Withdrawal amount must be positive.")
            return False
            
        if amount <= self._balance:
            self._balance -= amount
            print(f"[Withdraw] Success! Withdrew ${amount:.2f} from Account #{self.account_number}.")
            return True
        else:
            print(f"[Withdraw] Error: Insufficient funds in Account #{self.account_number}.")
            return False

    def get_balance(self):
        return self._balance

    def display_details(self):
        print(f"Account #: {self.account_number} | Owner: {self.owner} | Balance: ${self._balance:.2f}")


# 2. Subclass (Inheritance) - SavingsAccount
class SavingsAccount(Account):
    # Overrides parent constructor to add interest_rate
    def __init__(self, account_number, owner, balance=0.0, interest_rate=0.02):
        super().__init__(account_number, owner, balance)
        self.interest_rate = interest_rate
        # Limit the maximum amount allowed per single withdrawal transaction
        self.max_withdrawal_limit = 500.0

    # Polymorphism: Overriding the withdraw method to enforce limits
    def withdraw(self, amount):
        if amount > self.max_withdrawal_limit:
            print(f"[Withdraw] Limit Denied: Savings accounts cannot withdraw more than ${self.max_withdrawal_limit:.2f} per transaction!")
            return False
        # Call the parent class withdraw method to handle the actual math and checks
        return super().withdraw(amount)

    def apply_interest(self):
        interest_earned = self._balance * self.interest_rate
        self._balance += interest_earned
        print(f"[Interest] Applied {self.interest_rate*100:.1f}% interest. Earned: ${interest_earned:.2f}. New Balance: ${self._balance:.2f}")

    # Polymorphism: Overriding display_details to include interest info
    def display_details(self):
        print(f"Savings Account #: {self.account_number} | Owner: {self.owner} | Balance: ${self._balance:.2f} (Interest: {self.interest_rate*100:.1f}%)")


# 3. Main Demonstration Program
def main():
    print("==================================================")
    print("        Bank Account Management System            ")
    print("==================================================\n")

    # Creating account objects
    print("--- 1. Account Initialization ---")
    checking = Account("CK1001", "Alice Smith", 250.00)
    savings = SavingsAccount("SV2002", "Bob Jones", 1000.00, interest_rate=0.05)

    checking.display_details()
    savings.display_details()
    print()

    # Operations on standard checking account
    print("--- 2. Transactions: Checking Account ---")
    checking.deposit(150.00)
    checking.withdraw(50.00)
    checking.withdraw(500.00) # Should fail (insufficient funds)
    checking.display_details()
    print()

    # Operations on savings account (with transaction limits)
    print("--- 3. Transactions: Savings Account ---")
    savings.deposit(500.00)
    savings.withdraw(600.00) # Should fail (exceeds transaction limit)
    savings.withdraw(400.00) # Should succeed (within limits)
    savings.apply_interest() # Compound interest calculation
    savings.display_details()
    print()

    print("==================================================")


if __name__ == "__main__":
    main()
