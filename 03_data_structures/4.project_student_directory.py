# 4.project_student_directory.py
# Hands-on Project: Student Contact Directory
# This script stores student contact details inside a list of dictionaries.

# Initialize the directory with some starter data
directory = [
    {"name": "Alice", "phone": "123-4567", "email": "alice@school.edu"},
    {"name": "Bob", "phone": "987-6543", "email": "bob@school.edu"}
]

# A simple loop to keep the program running (we will cover loops in detail in Module 4!)
while True:
    print("\n================================")
    print("   Student Contact Directory    ")
    print("================================")
    print("1. View All Contacts")
    print("2. Add a New Contact")
    print("3. Search for a Contact")
    print("4. Exit")
    
    choice = input("\nEnter your choice (1-4): ")
    
    if choice == "1":
        print("\n--- Current Contacts ---")
        if not directory:
            print("The directory is empty.")
        else:
            # We iterate over the list of student dictionaries
            # index is 1-based for the user printout
            for index, contact in enumerate(directory, start=1):
                print(f"{index}. {contact['name']} - Phone: {contact['phone']}, Email: {contact['email']}")
                
    elif choice == "2":
        print("\n--- Add New Contact ---")
        new_name = input("Enter name: ")
        new_phone = input("Enter phone number: ")
        new_email = input("Enter email address: ")
        
        # Create a dictionary representing the new contact
        new_contact = {
            "name": new_name,
            "phone": new_phone,
            "email": new_email
        }
        
        # Append the new contact dictionary to the directory list
        directory.append(new_contact)
        print(f"\nSuccess! {new_name} has been added to the directory.")
        
    elif choice == "3":
        print("\n--- Search Contacts ---")
        search_name = input("Enter the student's name to search for: ")
        found = False
        
        # Search by checking if names match (case-insensitive search using .lower())
        for contact in directory:
            if contact["name"].lower() == search_name.lower():
                print(f"\nContact Found!")
                print(f"Name:  {contact['name']}")
                print(f"Phone: {contact['phone']}")
                print(f"Email: {contact['email']}")
                found = True
                break  # Exit the loop early since we found them
                
        if not found:
            print(f"\nStudent '{search_name}' was not found in the directory.")
            
    elif choice == "4":
        print("\nGoodbye! Exiting program.")
        break  # Exit the infinite while loop
        
    else:
        print("\nInvalid choice. Please enter a number between 1 and 4.")
