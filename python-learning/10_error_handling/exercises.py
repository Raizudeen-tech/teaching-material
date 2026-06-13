"""
Phase 10: Error Handling — Exercises
======================================
Practice handling errors gracefully in Python.
Complete each exercise by writing your code where indicated.

Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Hard
"""


# =============================================================================
# EXERCISE 1: Safe Division ⭐
# =============================================================================
# Write a function called safe_divide(a, b) that:
#   - Divides a by b and returns the result
#   - Handles ZeroDivisionError: return "Error: Cannot divide by zero"
#   - Handles TypeError: return "Error: Both inputs must be numbers"
#   - If successful, return the result rounded to 2 decimal places
#
# Test with:
#   safe_divide(10, 3)     → 3.33
#   safe_divide(10, 0)     → "Error: Cannot divide by zero"
#   safe_divide("10", 3)   → "Error: Both inputs must be numbers"
#
# Hint: Use try/except with multiple except blocks

def safe_divide(a, b):
    pass  # Your code here


# Uncomment to test:
# print(safe_divide(10, 3))       # 3.33
# print(safe_divide(10, 0))       # Error: Cannot divide by zero
# print(safe_divide("10", 3))     # Error: Both inputs must be numbers
# print(safe_divide(100, 7))      # 14.29


# =============================================================================
# EXERCISE 2: Safe Calculator ⭐⭐
# =============================================================================
# Write a function called safe_calculator(expression_str) that:
#   - Takes a string like "10 + 5" or "20 / 4"
#   - Parses the string to extract two numbers and an operator
#   - Performs the calculation and returns the result
#   - Handles all possible errors:
#     * ValueError: if numbers can't be parsed → "Error: Invalid numbers"
#     * ZeroDivisionError: if dividing by zero → "Error: Division by zero"
#     * Invalid operator → "Error: Unknown operator 'X'"
#     * Invalid format → "Error: Invalid expression format"
#
# Supported operators: +, -, *, /
#
# Test with:
#   safe_calculator("10 + 5")      → 15.0
#   safe_calculator("10 / 0")      → "Error: Division by zero"
#   safe_calculator("abc + 5")     → "Error: Invalid numbers"
#   safe_calculator("10 % 5")      → "Error: Unknown operator '%'"
#   safe_calculator("hello")       → "Error: Invalid expression format"
#
# Hint: Use str.split(" ") to break the string into parts
# Hint: Check if the split gives exactly 3 parts (number, operator, number)

def safe_calculator(expression_str):
    pass  # Your code here


# Uncomment to test:
# test_expressions = [
#     "10 + 5", "20 - 8", "6 * 7", "10 / 3",
#     "10 / 0", "abc + 5", "10 % 5", "hello",
# ]
# for expr in test_expressions:
#     print(f"  '{expr}' → {safe_calculator(expr)}")


# =============================================================================
# EXERCISE 3: Robust Input Validator ⭐⭐
# =============================================================================
# Write a function called get_valid_integer(prompt, min_val=None, max_val=None)
# that:
#   - Displays the prompt and reads user input
#   - Keeps asking until a valid integer is entered
#   - If min_val is provided, the number must be >= min_val
#   - If max_val is provided, the number must be <= max_val
#   - Returns the valid integer
#
# Example interaction:
#   get_valid_integer("Enter age: ", min_val=0, max_val=120)
#   User types "abc"    → "Invalid input! Please enter a whole number."
#   User types "-5"     → "Number must be at least 0."
#   User types "200"    → "Number must be at most 120."
#   User types "25"     → returns 25
#
# Hint: Use a while True loop with try/except
# Hint: After successfully converting to int, check the min/max bounds

def get_valid_integer(prompt, min_val=None, max_val=None):
    pass  # Your code here


# Uncomment to test (this is interactive — it will ask for input):
# age = get_valid_integer("Enter your age: ", min_val=0, max_val=120)
# print(f"Your age is: {age}")
#
# score = get_valid_integer("Enter score (0-100): ", min_val=0, max_val=100)
# print(f"Score recorded: {score}")


# =============================================================================
# EXERCISE 4: File Reader with Error Handling ⭐⭐
# =============================================================================
# Write a function called read_file_safely(filename) that:
#   - Attempts to open and read the given file
#   - Returns the file content as a string if successful
#   - Handles FileNotFoundError: return "Error: File '{filename}' not found"
#   - Handles PermissionError: return "Error: Permission denied for '{filename}'"
#   - Handles any other exception: return "Error: Unexpected error - {error_msg}"
#   - Uses a finally block to print "File operation completed."
#
# Also write a function called read_file_lines(filename) that:
#   - Reads a file and returns a list of lines (stripped of whitespace)
#   - Handles the same errors as above
#   - Returns an empty list on error
#
# Test by creating a test file and reading it, and also reading a non-existent file.
#
# Hint: Use the 'with' statement for file handling
# Hint: Use .strip() on each line to remove whitespace

def read_file_safely(filename):
    pass  # Your code here

def read_file_lines(filename):
    pass  # Your code here


# Uncomment to test:
# # First create a test file
# with open("test_file.txt", "w") as f:
#     f.write("Line 1\nLine 2\nLine 3\n")
#
# print(read_file_safely("test_file.txt"))       # Should print file content
# print(read_file_safely("nonexistent.txt"))      # Should print error
# print(read_file_lines("test_file.txt"))         # Should return ['Line 1', 'Line 2', 'Line 3']
# print(read_file_lines("nonexistent.txt"))       # Should return []
#
# # Cleanup
# import os
# os.remove("test_file.txt")


# =============================================================================
# EXERCISE 5: Age Validator with Custom Exception ⭐⭐⭐
# =============================================================================
# Create a custom exception class called InvalidAgeError that:
#   - Inherits from ValueError
#   - Takes the invalid age and a message
#   - Has attributes: self.age, self.message
#
# Write a function called validate_age(age) that:
#   - Raises TypeError if age is not an integer
#   - Raises InvalidAgeError if age < 0 (message: "Age cannot be negative")
#   - Raises InvalidAgeError if age > 150 (message: "Age is unrealistically high")
#   - Returns the age if valid
#
# Write a function called get_age_category(age) that:
#   - Uses validate_age to check the age
#   - Returns the category:
#     * 0-12: "Child"
#     * 13-17: "Teenager"
#     * 18-64: "Adult"
#     * 65+: "Senior"
#   - Returns "Invalid: {error_message}" if validation fails
#
# Hint: Custom exception: class InvalidAgeError(ValueError): ...
# Hint: In __init__, call super().__init__(message)

# class InvalidAgeError(ValueError):
#     pass  # Your code here

def validate_age(age):
    pass  # Your code here

def get_age_category(age):
    pass  # Your code here


# Uncomment to test:
# test_ages = [5, 15, 30, 70, -3, 200, "twenty", 0, 150]
# for age in test_ages:
#     print(f"  Age {str(age):>8} → {get_age_category(age)}")


# =============================================================================
# EXERCISE 6: Safe List Operations ⭐⭐
# =============================================================================
# Write the following functions with proper error handling:
#
# a) safe_get(lst, index, default=None):
#    Returns lst[index] or default if index is out of range.
#    Handles IndexError.
#
# b) safe_pop(lst, index=-1):
#    Removes and returns the item at index, or returns None if index is invalid.
#    Handles IndexError.
#
# c) safe_convert_list(str_list):
#    Takes a list of strings, converts each to int.
#    Returns (valid_numbers, errors) where:
#    - valid_numbers: list of successfully converted integers
#    - errors: list of strings that couldn't be converted
#
# Test with:
#   safe_get([1,2,3], 1)        → 2
#   safe_get([1,2,3], 10)       → None
#   safe_get([1,2,3], 10, "N/A") → "N/A"
#   safe_pop([1,2,3], 1)        → 2 (list becomes [1,3])
#   safe_pop([1,2,3], 10)       → None
#   safe_convert_list(["1","2","abc","4","xyz"]) → ([1,2,4], ["abc","xyz"])
#
# Hint: For safe_convert_list, loop through each item and try to convert

def safe_get(lst, index, default=None):
    pass  # Your code here

def safe_pop(lst, index=-1):
    pass  # Your code here

def safe_convert_list(str_list):
    pass  # Your code here


# Uncomment to test:
# print(safe_get([1, 2, 3], 1))
# print(safe_get([1, 2, 3], 10))
# print(safe_get([1, 2, 3], 10, "N/A"))
#
# my_list = [1, 2, 3, 4, 5]
# print(f"Popped: {safe_pop(my_list, 2)}, List: {my_list}")
# print(f"Popped: {safe_pop(my_list, 10)}, List: {my_list}")
#
# valid, errors = safe_convert_list(["1", "2", "abc", "4", "xyz"])
# print(f"Valid: {valid}, Errors: {errors}")


# =============================================================================
# BONUS: Bank Account with Full Error Handling ⭐⭐⭐
# =============================================================================
# Create a BankAccount class (or use functions) with:
#
# Custom exceptions:
#   - InsufficientFundsError (store balance, amount, deficit)
#   - InvalidAmountError (store amount)
#   - AccountLockedError
#
# Functions/Methods:
#   - create_account(name, initial_balance=0) → returns dict
#   - deposit(account, amount) → updated balance or raises error
#   - withdraw(account, amount) → updated balance or raises error
#   - transfer(from_account, to_account, amount) → performs transfer or raises error
#
# Rules:
#   - Amount must be positive (raise InvalidAmountError)
#   - Cannot withdraw more than balance (raise InsufficientFundsError)
#   - Cannot operate on locked accounts (raise AccountLockedError)
#   - Transfer should be atomic: if withdrawal fails, deposit shouldn't happen
#
# Hint: An account can be a dictionary: {"name": "Alice", "balance": 1000, "locked": False}
# Hint: transfer = withdraw from one + deposit to another

# Your code here


# Uncomment to test:
# alice = create_account("Alice", 1000)
# bob = create_account("Bob", 500)
#
# try:
#     deposit(alice, 200)
#     print(f"Alice's balance: {alice['balance']}")  # 1200
#
#     withdraw(bob, 100)
#     print(f"Bob's balance: {bob['balance']}")      # 400
#
#     transfer(alice, bob, 300)
#     print(f"After transfer: Alice={alice['balance']}, Bob={bob['balance']}")
#
#     withdraw(bob, 10000)  # Should raise InsufficientFundsError
# except InsufficientFundsError as e:
#     print(f"Insufficient funds: {e}")
# except InvalidAmountError as e:
#     print(f"Invalid amount: {e}")
