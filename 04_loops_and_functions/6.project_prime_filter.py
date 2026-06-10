# 6.project_prime_filter.py
# Hands-on Project: Prime Number Filter
# This script uses functions, loops, and conditional statements to filter prime numbers from a list.

def is_prime(number):
    """
    Returns True if a number is prime, False otherwise.
    A prime number is a number greater than 1 that has no positive divisors other than 1 and itself.
    """
    # Prime numbers must be greater than 1
    if number <= 1:
        return False
    
    # Check for factors from 2 up to number - 1
    for divisor in range(2, number):
        if number % divisor == 0:
            return False # Found a factor! Not a prime number.
            
    return True # No factors found, it is prime!


# Test List of numbers (can be modified by students)
numbers_to_test = [0, 1, 2, 3, 4, 11, 15, 17, 20, 23, 29, 30]

print("====================================")
print("       Prime Number Filter          ")
print("====================================")
print(f"Testing numbers: {numbers_to_test}\n")

# Lists to hold our results
prime_numbers = []
composite_numbers = []

# Loop through our test numbers and classify them
for num in numbers_to_test:
    if is_prime(num):
        print(f"Number {num:2d} is PRIME ✅")
        prime_numbers.append(num)
    else:
        print(f"Number {num:2d} is COMPOSITE/NEITHER ❌")
        composite_numbers.append(num)

print("\n--- Summary Results ---")
print(f"Prime Numbers:     {prime_numbers}")
print(f"Other Numbers:     {composite_numbers}")
print("====================================")
