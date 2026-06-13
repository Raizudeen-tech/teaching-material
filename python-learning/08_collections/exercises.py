"""
Phase 8: Collections - Exercises
==================================
Complete each exercise by replacing the 'pass' statements
and '...' placeholders with your own code.

Test your solutions by running this file:
    python exercises.py

Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Challenging
"""


# ============================================================
# EXERCISE 1: Student Marks System ⭐⭐
# ============================================================
# Create a dictionary-based student marks system.
#
# The program should:
#   1. Start with an empty dictionary
#   2. Show a menu with options:
#      a) Add student and marks
#      b) View all students and marks
#      c) Find a student's marks
#      d) Calculate class average
#      e) Find topper (highest marks)
#      f) Exit
#   3. Loop until the user chooses to exit
#
# Data structure:  {"Alice": 95, "Bob": 87, "Charlie": 72}
#
# Expected behavior:
#   Menu:
#   1. Add student
#   2. View all students
#   3. Find student
#   4. Class average
#   5. Find topper
#   6. Exit
#
#   Choice: 1
#   Enter student name: Alice
#   Enter marks: 95
#   Student added!
#
# Hint: Use a while loop for the menu. Use dict methods to
#       add, access, and iterate. Use max() with a key for topper.

def student_marks_system():
    print("--- Student Marks System ---")
    # Step 1: Create an empty dictionary for students
    # Step 2: Create a while loop with menu options
    # Step 3: Implement each option using dict operations
    # Step 4: For average, sum all values and divide by count
    # Step 5: For topper, find the key with the maximum value
    pass


# ============================================================
# EXERCISE 2: Contact Book ⭐⭐
# ============================================================
# Build a contact book that stores name, phone, and email.
#
# Features:
#   1. Add a contact (name, phone, email)
#   2. Search for a contact by name
#   3. Delete a contact
#   4. Display all contacts
#   5. Exit
#
# Data structure (nested dict):
#   {
#       "Alice": {"phone": "555-0101", "email": "alice@mail.com"},
#       "Bob": {"phone": "555-0102", "email": "bob@mail.com"},
#   }
#
# Make search case-insensitive (search "alice" finds "Alice").
#
# Hint: Use a nested dictionary. For case-insensitive search,
#       compare .lower() versions of names.

def contact_book():
    print("--- Contact Book ---")
    # Step 1: Create an empty dictionary for contacts
    # Step 2: Create a while loop with menu options
    # Step 3: Add — get name, phone, email and add to dict
    # Step 4: Search — get name and look up in dict
    # Step 5: Delete — get name and remove from dict
    # Step 6: Display — loop through and show all contacts
    pass


# ============================================================
# EXERCISE 3: Inventory Tracker ⭐⭐⭐
# ============================================================
# Build an inventory tracking system for a small store.
#
# Each item has: name, quantity, price per unit.
#
# Features:
#   1. Add item (name, quantity, price)
#   2. Update quantity (add or remove stock)
#   3. View all items with total value (quantity × price)
#   4. Search for an item
#   5. Show total inventory value (sum of all items' values)
#   6. Show items that are low in stock (quantity < 5)
#   7. Exit
#
# Data structure:
#   {
#       "Apple":  {"quantity": 50, "price": 2.50},
#       "Banana": {"quantity": 30, "price": 1.75},
#   }
#
# Hint: For total value of an item: quantity × price.
#       For low stock, check if quantity < 5.

def inventory_tracker():
    print("--- Inventory Tracker ---")
    # Step 1: Create an empty dictionary for inventory
    # Step 2: Create a while loop with menu options
    # Step 3: Implement each feature
    # Step 4: Format output neatly using f-strings
    pass


# ============================================================
# EXERCISE 4: Remove Duplicates from a List ⭐
# ============================================================
# Given a list with duplicate values, create a new list with
# duplicates removed while preserving the original order.
#
# Example:
#   Input:  [4, 2, 7, 2, 4, 1, 7, 8, 1, 3]
#   Output: [4, 2, 7, 1, 8, 3]
#
# Note: Simply using set() would remove duplicates but loses order.
#       Your solution should preserve order.
#
# Hint: Loop through the list. Use a set to track seen items.
#       If an item hasn't been seen, add it to the result list
#       and the seen set.

def remove_duplicates():
    print("--- Remove Duplicates ---")
    # Step 1: Define a list with duplicates
    numbers = [4, 2, 7, 2, 4, 1, 7, 8, 1, 3]
    # Step 2: Create an empty list for results and an empty set for tracking
    # Step 3: Loop through the list
    # Step 4: If item not in seen set, add to result and seen
    # Step 5: Print original and deduplicated lists
    pass


# ============================================================
# EXERCISE 5: Frequency Counter ⭐⭐
# ============================================================
# Count the frequency of each element in a list and display
# the results sorted by frequency (most frequent first).
#
# Example:
#   Input:  ["apple", "banana", "apple", "cherry", "banana", "apple"]
#   Output:
#     apple:  3 ███
#     banana: 2 ██
#     cherry: 1 █
#
# Also try with a sentence — count word frequency.
#
# Hint: Use a dictionary to count occurrences. Loop through
#       the list and increment the count for each item.
#       Use sorted() with a key to sort by frequency.

def frequency_counter():
    print("--- Frequency Counter ---")
    # Step 1: Define a list of items
    items = ["apple", "banana", "apple", "cherry", "banana", "apple",
             "mango", "cherry", "banana", "apple"]
    # Step 2: Count frequency using a dictionary
    # Step 3: Sort by frequency (descending)
    # Step 4: Display with a bar chart (use █ character)
    pass


# ============================================================
# EXERCISE 6: Shopping List Manager ⭐⭐
# ============================================================
# Build a shopping list manager with these features:
#
#   1. Add item (with optional quantity, default 1)
#   2. Remove item
#   3. Mark item as bought
#   4. View shopping list (show status: bought/pending)
#   5. View only pending items
#   6. Clear all bought items
#   7. Exit
#
# Data structure (list of dicts):
#   [
#       {"item": "Milk", "quantity": 2, "bought": False},
#       {"item": "Bread", "quantity": 1, "bought": True},
#   ]
#
# Expected display:
#   Shopping List:
#   1. [✓] Milk (x2)
#   2. [ ] Bread (x1)
#   3. [ ] Eggs (x12)
#
# Hint: Use a list of dictionaries. Each dict represents one item.
#       Use boolean for 'bought' status.

def shopping_list_manager():
    print("--- Shopping List Manager ---")
    # Step 1: Create an empty list for shopping items
    # Step 2: Create a while loop with menu options
    # Step 3: Add — append a new dict to the list
    # Step 4: Remove — find and remove the item dict
    # Step 5: Mark bought — update the 'bought' key
    # Step 6: View — loop and display with status symbols
    pass


# ============================================================
# EXERCISE 7: Set Operations Challenge ⭐⭐
# ============================================================
# You have data about students enrolled in different courses.
# Use set operations to answer questions.
#
# Given:
#   math_students = {"Alice", "Bob", "Charlie", "Diana", "Eve"}
#   science_students = {"Bob", "Diana", "Frank", "Grace"}
#   english_students = {"Alice", "Charlie", "Eve", "Frank", "Henry"}
#
# Find:
#   1. Students enrolled in ALL three courses
#   2. Students enrolled in Math OR Science (but not both)
#   3. Students enrolled in at least one course (total unique students)
#   4. Students enrolled in Math but NOT in English
#   5. Students enrolled in exactly two courses
#
# Hint: Use &, |, -, ^ operators for set operations.
#       For #5, think about which students are in at least 2
#       courses vs all 3.

def set_operations_challenge():
    print("--- Set Operations Challenge ---")
    math_students = {"Alice", "Bob", "Charlie", "Diana", "Eve"}
    science_students = {"Bob", "Diana", "Frank", "Grace"}
    english_students = {"Alice", "Charlie", "Eve", "Frank", "Henry"}

    # Step 1: Find students in ALL three courses (intersection of all three)
    # Step 2: Find students in Math OR Science but not both (symmetric difference)
    # Step 3: Find all unique students (union of all three)
    # Step 4: Find Math-only students not in English (difference)
    # Step 5: Find students in exactly two courses
    pass


# ============================================================
# Run the exercises — uncomment the ones you want to test
# ============================================================
if __name__ == "__main__":
    # Uncomment one at a time to test your solutions:

    # student_marks_system()
    # contact_book()
    # inventory_tracker()
    # remove_duplicates()
    # frequency_counter()
    # shopping_list_manager()
    # set_operations_challenge()

    print("\nUncomment the exercises in the main block to test them!")
