# 3.tuples_and_sets.py
# This script covers tuples (immutable) and sets (unique, unordered).

print("--- 1. Tuples (Ordered & Immutable) ---")
# Tuples are created using parentheses ()
coordinates = (40.7128, -74.0060)
print(f"Coordinates tuple: {coordinates}")
print(f"Latitude: {coordinates[0]}")
print(f"Longitude: {coordinates[1]}")

# Showing Immutability
# Un-comment the line below to show students the TypeError crash!
# coordinates[0] = 34.0522 

# Why use tuples? 
# They are faster than lists, and protect data that shouldn't change.
# You can unpack tuples easily:
lat, lon = coordinates
print(f"Unpacked -> Lat: {lat}, Lon: {lon}")
print()


print("--- 2. Sets (Unordered & Unique) ---")
# Sets are created using curly braces {} with single elements
color_set = {"red", "green", "blue", "red"}
print(f"Set values (notice 'red' is only printed once!): {color_set}")

# Adding and removing
color_set.add("yellow")
color_set.remove("blue")
print(f"Modified set: {color_set}")

# Sets are highly optimized for membership checking
print(f"Is 'green' in set?: {'green' in color_set}")
print()


print("--- 3. Using Sets to Remove Duplicates ---")
# If you have a list with duplicates, you can convert it to a set to remove them:
duplicate_list = [1, 2, 2, 3, 4, 4, 4, 5]
unique_list = list(set(duplicate_list))
print(f"Original list: {duplicate_list}")
print(f"Unique list: {unique_list}")
print()


print("--- 4. Set Mathematics (Optional/Bonus) ---")
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

# Union (all unique items from both)
print(f"Union: {set_a.union(set_b)}") # {1, 2, 3, 4, 5, 6}

# Intersection (items in BOTH sets)
print(f"Intersection: {set_a.intersection(set_b)}") # {3, 4}

# Difference (items in A but not B)
print(f"Difference (A - B): {set_a.difference(set_b)}") # {1, 2}
