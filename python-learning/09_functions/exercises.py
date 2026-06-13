"""
Phase 9: Functions — Exercises
================================
Practice defining and using functions.
Complete each exercise by writing your function where indicated.
Test each function by calling it with different inputs.

Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Hard
"""


# =============================================================================
# EXERCISE 1: Calculator Functions ⭐
# =============================================================================
# Create four functions: add, subtract, multiply, divide
# Each function should:
#   - Take two numbers as parameters
#   - Return the result of the operation
#   - The divide function should return "Cannot divide by zero" if b is 0
#
# Test with: add(10, 5), subtract(10, 5), multiply(10, 5), divide(10, 5), divide(10, 0)
# Expected: 15, 5, 50, 2.0, "Cannot divide by zero"

# Hint: Use the / operator for division. Check for zero before dividing.

def add(a, b):
    pass  # Your code here

def subtract(a, b):
    pass  # Your code here

def multiply(a, b):
    pass  # Your code here

def divide(a, b):
    pass  # Your code here


# Uncomment to test:
# print(f"add(10, 5) = {add(10, 5)}")
# print(f"subtract(10, 5) = {subtract(10, 5)}")
# print(f"multiply(10, 5) = {multiply(10, 5)}")
# print(f"divide(10, 5) = {divide(10, 5)}")
# print(f"divide(10, 0) = {divide(10, 0)}")


# =============================================================================
# EXERCISE 2: Prime Number Checker ⭐⭐
# =============================================================================
# Write a function called is_prime(n) that:
#   - Takes an integer n as input
#   - Returns True if n is a prime number, False otherwise
#   - Handle edge cases: numbers less than 2 are not prime
#
# A prime number is only divisible by 1 and itself.
# Examples: 2, 3, 5, 7, 11, 13 are prime. 4, 6, 8, 9, 10 are not.
#
# Test with: is_prime(7) → True, is_prime(10) → False, is_prime(1) → False
#
# Hint: You only need to check divisors up to the square root of n.
# Hint: Use a loop from 2 to int(n**0.5) + 1

def is_prime(n):
    pass  # Your code here


# Uncomment to test:
# test_numbers = [1, 2, 3, 4, 5, 10, 13, 17, 20, 29]
# for num in test_numbers:
#     print(f"is_prime({num}) = {is_prime(num)}")


# =============================================================================
# EXERCISE 3: Factorial Function ⭐⭐
# =============================================================================
# Write TWO versions of a factorial function:
#
# a) factorial_iterative(n) — using a loop
# b) factorial_recursive(n) — using recursion (function calls itself)
#
# Factorial: n! = n × (n-1) × (n-2) × ... × 1
# Examples: 5! = 120, 3! = 6, 0! = 1, 1! = 1
#
# Test with: factorial_iterative(5) → 120, factorial_recursive(5) → 120
#
# Hint (iterative): Start with result = 1, multiply by each number from 1 to n
# Hint (recursive): Base case is n == 0 or n == 1, return n * factorial(n-1)

def factorial_iterative(n):
    pass  # Your code here

def factorial_recursive(n):
    pass  # Your code here


# Uncomment to test:
# for i in range(8):
#     print(f"{i}! = {factorial_iterative(i)} (iterative) = {factorial_recursive(i)} (recursive)")


# =============================================================================
# EXERCISE 4: Password Strength Checker ⭐⭐
# =============================================================================
# Write a function called check_password_strength(password) that:
#   - Takes a password string as input
#   - Returns a string: "Weak", "Medium", or "Strong"
#
# Criteria:
#   - Weak: Less than 6 characters
#   - Medium: 6+ characters AND has both letters and numbers
#   - Strong: 8+ characters AND has uppercase, lowercase, digits, AND special characters
#
# Special characters: !@#$%^&*()_+-=
#
# Test with:
#   check_password_strength("abc")        → "Weak"
#   check_password_strength("hello1")     → "Medium"
#   check_password_strength("Hello@123")  → "Strong"
#
# Hint: Use string methods like .isalpha(), .isdigit(), .isupper(), .islower()
# Hint: Use any() with a generator to check if any character meets a condition

def check_password_strength(password):
    pass  # Your code here


# Uncomment to test:
# test_passwords = ["abc", "hello1", "HelloWorld", "Hello@123", "H3!lo", "abcdef123"]
# for pwd in test_passwords:
#     print(f"'{pwd}' → {check_password_strength(pwd)}")


# =============================================================================
# EXERCISE 5: Temperature Converter ⭐
# =============================================================================
# Write two functions:
#
# a) celsius_to_fahrenheit(celsius) — converts Celsius to Fahrenheit
#    Formula: F = (C × 9/5) + 32
#
# b) fahrenheit_to_celsius(fahrenheit) — converts Fahrenheit to Celsius
#    Formula: C = (F - 32) × 5/9
#
# Both should return the result rounded to 2 decimal places.
#
# Test with:
#   celsius_to_fahrenheit(100) → 212.0
#   celsius_to_fahrenheit(0)   → 32.0
#   fahrenheit_to_celsius(98.6) → 37.0
#
# Hint: Use round(value, 2) to round to 2 decimal places

def celsius_to_fahrenheit(celsius):
    pass  # Your code here

def fahrenheit_to_celsius(fahrenheit):
    pass  # Your code here


# Uncomment to test:
# temps_c = [0, 25, 37, 100]
# for c in temps_c:
#     f = celsius_to_fahrenheit(c)
#     print(f"{c}°C = {f}°F")
#
# temps_f = [32, 77, 98.6, 212]
# for f in temps_f:
#     c = fahrenheit_to_celsius(f)
#     print(f"{f}°F = {c}°C")


# =============================================================================
# EXERCISE 6: Fibonacci Function ⭐⭐⭐
# =============================================================================
# Write a function called fibonacci(n) that:
#   - Takes a positive integer n
#   - Returns a list of the first n Fibonacci numbers
#
# Fibonacci sequence: each number is the sum of the two before it
# Sequence: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...
#
# Test with:
#   fibonacci(1)  → [0]
#   fibonacci(5)  → [0, 1, 1, 2, 3]
#   fibonacci(10) → [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
#
# Hint: Start with a list [0, 1], then keep appending the sum of the last two
# Hint: Handle edge cases where n is 1 or 2

def fibonacci(n):
    pass  # Your code here


# Uncomment to test:
# for count in [1, 2, 5, 10]:
#     print(f"fibonacci({count}) = {fibonacci(count)}")


# =============================================================================
# EXERCISE 7: Student Grade Report ⭐⭐⭐
# =============================================================================
# Write the following functions:
#
# a) calculate_average(marks) — Takes a list of marks, returns the average
#    rounded to 2 decimal places.
#
# b) get_grade(average) — Takes an average and returns a grade:
#    90+ → "A+", 80-89 → "A", 70-79 → "B", 60-69 → "C",
#    50-59 → "D", below 50 → "F"
#
# c) generate_report(name, marks) — Takes student name and list of marks.
#    Returns a formatted string:
#    "Student: {name} | Average: {avg} | Grade: {grade} | Status: Pass/Fail"
#    (Pass if grade is not "F", otherwise Fail)
#
# This exercise practices: multiple functions working together, return values
#
# Test with:
#   generate_report("Alice", [85, 90, 78, 92, 88])
#   → "Student: Alice | Average: 86.6 | Grade: A | Status: Pass"
#
# Hint: Call calculate_average inside generate_report
# Hint: Call get_grade inside generate_report

def calculate_average(marks):
    pass  # Your code here

def get_grade(average):
    pass  # Your code here

def generate_report(name, marks):
    pass  # Your code here


# Uncomment to test:
# students = {
#     "Alice": [85, 90, 78, 92, 88],
#     "Bob": [45, 52, 38, 41, 49],
#     "Charlie": [72, 68, 75, 80, 65],
#     "Diana": [95, 98, 92, 97, 100],
# }
# for name, marks in students.items():
#     print(generate_report(name, marks))


# =============================================================================
# BONUS EXERCISE: Mini Calculator with History ⭐⭐⭐
# =============================================================================
# Create a set of functions that work together as a calculator with history:
#
# a) perform_operation(a, b, operation) — Takes two numbers and an operation
#    string ("+", "-", "*", "/"). Returns the result or an error message.
#
# b) format_calculation(a, b, operation, result) — Returns a formatted string
#    like "10 + 5 = 15"
#
# Then write a program that:
#   - Asks the user for two numbers and an operation
#   - Performs the calculation
#   - Stores each calculation string in a list (history)
#   - Lets the user type "history" to see all past calculations
#   - Lets the user type "quit" to exit
#
# Hint: Use a while loop with the functions above
# Hint: Store formatted strings in a list

def perform_operation(a, b, operation):
    pass  # Your code here

def format_calculation(a, b, operation, result):
    pass  # Your code here

# Uncomment the main program below once your functions are ready:
# history = []
# while True:
#     user_input = input("Enter operation (or 'history'/'quit'): ").strip()
#     if user_input.lower() == "quit":
#         print("Goodbye!")
#         break
#     elif user_input.lower() == "history":
#         if history:
#             print("\n--- Calculation History ---")
#             for i, calc in enumerate(history, 1):
#                 print(f"  {i}. {calc}")
#             print()
#         else:
#             print("No calculations yet.\n")
#     else:
#         try:
#             a = float(input("Enter first number: "))
#             b = float(input("Enter second number: "))
#             operation = input("Enter operation (+, -, *, /): ").strip()
#             result = perform_operation(a, b, operation)
#             calc_str = format_calculation(a, b, operation, result)
#             history.append(calc_str)
#             print(f"Result: {calc_str}\n")
#         except ValueError:
#             print("Invalid input. Please enter numbers.\n")
