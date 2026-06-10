# 3.api_requests.py
# Hands-on Practice: Making Web API requests in Python using the requests library.
#
# IMPORTANT: Before running this script, make sure requests is installed!
# Run: pip install requests
# (Refer to Module 6 for virtual environments and package installation)

import requests

# We will fetch mock user profiles from JSONPlaceholder (a free dummy REST API)
url = "https://jsonplaceholder.typicode.com/users"

print("=========================================")
print("      Fetching User Profiles via API     ")
print("=========================================\n")

try:
    # 1. Send GET request to the API
    print(f"Connecting to: {url} ...")
    response = requests.get(url, timeout=5)
    
    # 2. Check the HTTP response status code
    print(f"Response Status Code: {response.status_code}")
    
    # HTTP status 200 means success
    if response.status_code == 200:
        # 3. Parse JSON response into a Python list of dictionaries
        users = response.json()
        print(f"Successfully retrieved {len(users)} user profiles!\n")
        
        # 4. Loop through the users list and print details of the first 3 users
        print("--- First 3 User Profiles ---")
        for user in users[:3]:
            user_id = user["id"]
            name = user["name"]
            username = user["username"]
            email = user["email"]
            company_name = user["company"]["name"]
            
            print(f"ID: {user_id} | Name: {name} ({username})")
            print(f"  Email:   {email}")
            print(f"  Company: {company_name}")
            print("-" * 30)
            
    else:
        print(f"API Error: Server returned status code {response.status_code}")

except requests.exceptions.Timeout:
    print("Error: The request timed out.")
except requests.exceptions.ConnectionError:
    print("Error: Could not connect to the network. Please check your internet connection.")
except requests.exceptions.RequestException as e:
    print(f"An unexpected API error occurred: {e}")

print("\n=========================================")
