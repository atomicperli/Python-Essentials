# 3.inheritance_and_polymorphism.py
# This script covers Inheritance (subclasses) and Polymorphism (method overriding).

# 1. Parent Class (Superclass)
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def start_engine(self):
        return "The vehicle's engine is running."

    def description(self):
        return f"{self.brand} {self.model}"


# 2. Child Class (Subclass) - Inherits from Vehicle
# Syntax: class ChildClass(ParentClass):
class Car(Vehicle):
    def __init__(self, brand, model, num_doors):
        # Call the parent constructor using super() to initialize brand and model
        super().__init__(brand, model)
        self.num_doors = num_doors

    # Polymorphism: Overriding the description method
    def description(self):
        return f"{self.brand} {self.model} with {self.num_doors} doors"


# 3. Another Child Class (Subclass) - Overrides differently
class Motorcycle(Vehicle):
    # Override start_engine method for unique motorcycle sound
    def start_engine(self):
        return "Vroom! The motorcycle engine roars to life."


print("--- 1. Testing Inheritance ---")
my_car = Car("Toyota", "Corolla", 4)
print(f"Vehicle: {my_car.description()}")
# Calls inherited method from Vehicle
print(f"Engine status: {my_car.start_engine()}")
print()


print("--- 2. Testing Polymorphism (Overriding) ---")
my_bike = Motorcycle("Harley-Davidson", "Iron 883")
print(f"Vehicle: {my_bike.description()}") # Calls base description() since Motorcycle didn't override it
print(f"Engine status: {my_bike.start_engine()}") # Calls overridden start_engine()
print()


print("--- 3. Polymorphism in action (Looping through types) ---")
# Create a list containing different types of Vehicle instances
garage = [
    Vehicle("Generic", "Cart"),
    Car("Honda", "Civic", 2),
    Motorcycle("Yamaha", "R1")
]

# Even though they are different classes, we can call the same methods because
# they inherit from the same parent structure!
for vehicle in garage:
    print(f"Checking {vehicle.brand}: {vehicle.start_engine()}")
