# 1.class_basics.py
# This script covers the basics of defining a Class, using __init__, and self.

# 1. Define a Class
class Dog:
    """A simple class representing a Dog."""
    
    # The __init__ method is the constructor
    # It initializes the attributes (properties) of the object when created
    def __init__(self, name, breed, age):
        self.name = name     # Instance variable
        self.breed = breed   # Instance variable
        self.age = age       # Instance variable

    # Instance Method (behavior)
    # Note: 'self' must be the first parameter in all instance methods!
    def bark(self):
        print(f"{self.name} says: Woof! Woof!")

    def get_human_age(self):
        # Calculates human equivalent age
        return self.age * 7


print("--- 1. Creating Instances (Objects) ---")
# Instantiate objects of the Dog class
dog1 = Dog("Buddy", "Golden Retriever", 3)
dog2 = Dog("Bella", "Poodle", 2)

# Accessing attributes using dot notation (.)
print(f"Dog 1 - Name: {dog1.name}, Breed: {dog1.breed}, Age: {dog1.age}")
print(f"Dog 2 - Name: {dog2.name}, Breed: {dog2.breed}, Age: {dog2.age}")
print()


print("--- 2. Calling Methods ---")
# Call instance methods on our objects
dog1.bark()
dog2.bark()

print(f"{dog1.name} is {dog1.get_human_age()} in human years.")
print(f"{dog2.name} is {dog2.get_human_age()} in human years.")
print()


print("--- 3. Modifying Attributes ---")
# You can modify attributes directly
dog2.age = 3
print(f"Bella's new age: {dog2.age}")
print(f"Bella's new human age: {dog2.get_human_age()}")
