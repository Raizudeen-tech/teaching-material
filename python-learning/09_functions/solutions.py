"""
Phase 9: Functions — Solutions
================================
Complete solutions with explanations for all exercises.
"""


# =============================================================================
# EXERCISE 1: Calculator Functions ⭐
# =============================================================================

def add(a, b):
    """Add two numbers and return the result."""
    return a + b

def subtract(a, b):
    """Subtract b from a and return the result."""
    return a - b

def multiply(a, b):
    """Multiply two numbers and return the result."""
    return a * b

def divide(a, b):
    """
    Divide a by b and return the result.
    Returns error message if b is zero.
    """
    if b == 0:
        return "Cannot divide by zero"
    return a / b

# Test
print("=" * 50)
print("EXERCISE 1: Calculator Functions")
print("=" * 50)
print(f"add(10, 5) = {add(10, 5)}")           # 15
print(f"subtract(10, 5) = {subtract(10, 5)}") # 5
print(f"multiply(10, 5) = {multiply(10, 5)}") # 50
print(f"divide(10, 5) = {divide(10, 5)}")     # 2.0
print(f"divide(10, 0) = {divide(10, 0)}")     # Cannot divide by zero
print()


# =============================================================================
# EXERCISE 2: Prime Number Checker ⭐⭐
# =============================================================================

def is_prime(n):
    """
    Check if a number is prime.
    
    A prime number is greater than 1 and divisible only by 1 and itself.
    We only need to check divisors up to √n for efficiency.
    """
    # Numbers less than 2 are not prime
    if n < 2:
        return False
    
    # 2 is the only even prime number
    if n == 2:
        return True
    
    # All other even numbers are not prime
    if n % 2 == 0:
        return False
    
    # Check odd divisors from 3 to √n
    # If n is divisible by any of these, it's not prime
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    
    return True

# Test
print("=" * 50)
print("EXERCISE 2: Prime Number Checker")
print("=" * 50)
test_numbers = [1, 2, 3, 4, 5, 10, 13, 17, 20, 29]
for num in test_numbers:
    print(f"is_prime({num}) = {is_prime(num)}")
print()


# =============================================================================
# EXERCISE 3: Factorial Function ⭐⭐
# =============================================================================

def factorial_iterative(n):
    """
    Calculate factorial using iteration (loop).
    n! = 1 × 2 × 3 × ... × n
    0! = 1 by definition.
    """
    result = 1
    for i in range(1, n + 1):
        result *= i   # Multiply result by each number from 1 to n
    return result

def factorial_recursive(n):
    """
    Calculate factorial using recursion.
    Base case: 0! = 1 and 1! = 1
    Recursive case: n! = n × (n-1)!
    """
    # Base case
    if n == 0 or n == 1:
        return 1
    # Recursive case
    return n * factorial_recursive(n - 1)

# Test
print("=" * 50)
print("EXERCISE 3: Factorial Function")
print("=" * 50)
for i in range(8):
    iter_result = factorial_iterative(i)
    recur_result = factorial_recursive(i)
    print(f"{i}! = {iter_result} (iterative) = {recur_result} (recursive)")
print()


# =============================================================================
# EXERCISE 4: Password Strength Checker ⭐⭐
# =============================================================================

def check_password_strength(password):
    """
    Check the strength of a password.
    
    Weak:   Less than 6 characters
    Medium: 6+ characters with both letters and numbers
    Strong: 8+ characters with uppercase, lowercase, digits, and special chars
    """
    length = len(password)
    
    # Check various character types
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in "!@#$%^&*()_+-=" for c in password)
    has_letters = any(c.isalpha() for c in password)
    
    # Determine strength
    if length < 6:
        return "Weak"
    elif length >= 8 and has_upper and has_lower and has_digit and has_special:
        return "Strong"
    elif has_letters and has_digit:
        return "Medium"
    else:
        return "Weak"

# Test
print("=" * 50)
print("EXERCISE 4: Password Strength Checker")
print("=" * 50)
test_passwords = ["abc", "hello1", "HelloWorld", "Hello@123", "H3!lo", "abcdef123"]
for pwd in test_passwords:
    print(f"'{pwd}' → {check_password_strength(pwd)}")
print()


# =============================================================================
# EXERCISE 5: Temperature Converter ⭐
# =============================================================================

def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit: F = (C × 9/5) + 32"""
    return round((celsius * 9 / 5) + 32, 2)

def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius: C = (F - 32) × 5/9"""
    return round((fahrenheit - 32) * 5 / 9, 2)

# Test
print("=" * 50)
print("EXERCISE 5: Temperature Converter")
print("=" * 50)
temps_c = [0, 25, 37, 100]
for c in temps_c:
    f = celsius_to_fahrenheit(c)
    print(f"{c}°C = {f}°F")

temps_f = [32, 77, 98.6, 212]
for f in temps_f:
    c = fahrenheit_to_celsius(f)
    print(f"{f}°F = {c}°C")
print()


# =============================================================================
# EXERCISE 6: Fibonacci Function ⭐⭐⭐
# =============================================================================

def fibonacci(n):
    """
    Return a list of the first n Fibonacci numbers.
    
    Fibonacci sequence: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...
    Each number is the sum of the two preceding numbers.
    """
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    # Start with the first two numbers
    fib_list = [0, 1]
    
    # Generate remaining numbers
    for i in range(2, n):
        next_num = fib_list[i - 1] + fib_list[i - 2]
        fib_list.append(next_num)
    
    return fib_list

# Test
print("=" * 50)
print("EXERCISE 6: Fibonacci Function")
print("=" * 50)
for count in [1, 2, 5, 10]:
    print(f"fibonacci({count}) = {fibonacci(count)}")
print()


# =============================================================================
# EXERCISE 7: Student Grade Report ⭐⭐⭐
# =============================================================================

def calculate_average(marks):
    """
    Calculate the average of a list of marks.
    Returns the average rounded to 2 decimal places.
    """
    if not marks:   # Handle empty list
        return 0
    return round(sum(marks) / len(marks), 2)

def get_grade(average):
    """
    Determine grade based on average marks.
    
    90+ → A+, 80-89 → A, 70-79 → B,
    60-69 → C, 50-59 → D, below 50 → F
    """
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"

def generate_report(name, marks):
    """
    Generate a formatted report for a student.
    Uses calculate_average and get_grade functions.
    """
    avg = calculate_average(marks)
    grade = get_grade(avg)
    status = "Pass" if grade != "F" else "Fail"
    return f"Student: {name} | Average: {avg} | Grade: {grade} | Status: {status}"

# Test
print("=" * 50)
print("EXERCISE 7: Student Grade Report")
print("=" * 50)
students = {
    "Alice": [85, 90, 78, 92, 88],
    "Bob": [45, 52, 38, 41, 49],
    "Charlie": [72, 68, 75, 80, 65],
    "Diana": [95, 98, 92, 97, 100],
}
for name, marks in students.items():
    print(generate_report(name, marks))
print()


# =============================================================================
# BONUS EXERCISE: Mini Calculator with History ⭐⭐⭐
# =============================================================================

def perform_operation(a, b, operation):
    """
    Perform a math operation on two numbers.
    
    Parameters:
        a (float): First number
        b (float): Second number
        operation (str): One of "+", "-", "*", "/"
    
    Returns:
        float or str: Result of the operation, or error message
    """
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        if b == 0:
            return "Error: Division by zero"
        return a / b
    else:
        return f"Error: Unknown operation '{operation}'"

def format_calculation(a, b, operation, result):
    """
    Format a calculation as a readable string.
    
    Example: format_calculation(10, 5, "+", 15) → "10.0 + 5.0 = 15"
    """
    # Format numbers nicely (remove unnecessary .0)
    def fmt(num):
        if isinstance(num, str):
            return num
        return int(num) if num == int(num) else num
    
    return f"{fmt(a)} {operation} {fmt(b)} = {fmt(result)}"

# Test
print("=" * 50)
print("BONUS: Mini Calculator with History")
print("=" * 50)
# Demonstrate the functions without interactive input
test_calcs = [
    (10, 5, "+"),
    (10, 5, "-"),
    (10, 5, "*"),
    (10, 5, "/"),
    (10, 0, "/"),
]
history = []
for a, b, op in test_calcs:
    result = perform_operation(a, b, op)
    calc_str = format_calculation(a, b, op, result)
    history.append(calc_str)
    print(f"  {calc_str}")

print("\n--- Calculation History ---")
for i, calc in enumerate(history, 1):
    print(f"  {i}. {calc}")
