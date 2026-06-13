"""
Phase 9: Functions — Code Examples
===================================
Functions are reusable blocks of code that perform specific tasks.
They are one of the MOST IMPORTANT concepts in programming.
"""

# =============================================================================
# 1. DEFINING AND CALLING A BASIC FUNCTION
# =============================================================================

# A function is defined using the 'def' keyword
# The function body is indented

def greet():
    """A simple function that prints a greeting."""
    print("Hello, World!")

# Calling (running) the function — just use its name followed by ()
greet()       # Output: Hello, World!
greet()       # You can call it as many times as you want!


# =============================================================================
# 2. FUNCTIONS WITH PARAMETERS AND ARGUMENTS
# =============================================================================

# Parameters are placeholders in the function definition
# Arguments are actual values passed when calling the function

def greet_person(name):
    """Greet a specific person by name."""
    print(f"Hello, {name}!")

greet_person("Alice")    # Output: Hello, Alice!
greet_person("Bob")      # Output: Hello, Bob!

# Multiple parameters — the order matters (positional arguments)
def introduce(name, age, city):
    """Introduce a person with their details."""
    print(f"My name is {name}, I'm {age} years old, and I live in {city}.")

introduce("Rahul", 22, "Delhi")
# Output: My name is Rahul, I'm 22 years old, and I live in Delhi.


# =============================================================================
# 3. RETURN VALUES
# =============================================================================

# The 'return' statement sends a value back to the caller
# Without return, a function returns None

def add(a, b):
    """Add two numbers and return the result."""
    return a + b

result = add(10, 20)
print(f"10 + 20 = {result}")    # Output: 10 + 20 = 30

# You can use the return value directly in expressions
total = add(5, 3) + add(10, 7)
print(f"Total: {total}")        # Output: Total: 25

# Demonstrating that functions without return give None
def say_hello(name):
    """This function prints but does NOT return anything."""
    print(f"Hello, {name}!")

return_value = say_hello("Alice")
print(f"Return value: {return_value}")  # Output: Return value: None

# IMPORTANT: return vs print
# - return: sends value back, can be stored/used later
# - print: just displays on screen, value is lost

def square_with_return(n):
    """Returns the square — you can use the result."""
    return n ** 2

def square_with_print(n):
    """Prints the square — you CANNOT use the result."""
    print(n ** 2)

# With return, you can store and reuse
x = square_with_return(5)
print(f"Square of 5 is {x}, double that is {x * 2}")

# With print, you can't do anything with the result
y = square_with_print(5)   # Prints 25, but y is None
# print(y * 2)             # ❌ This would cause an error! None * 2 fails


# =============================================================================
# 4. DEFAULT PARAMETERS
# =============================================================================

# Default parameters have pre-assigned values
# They're used when the caller doesn't provide that argument

def greet_with_style(name, greeting="Hello", punctuation="!"):
    """Greet someone with customizable greeting and punctuation."""
    print(f"{greeting}, {name}{punctuation}")

greet_with_style("Alice")                           # Hello, Alice!
greet_with_style("Bob", "Good morning")             # Good morning, Bob!
greet_with_style("Charlie", "Hey", "!!!")            # Hey, Charlie!!!

# Real-world example: calculating price with optional tax
def calculate_price(amount, tax_rate=0.18, discount=0):
    """
    Calculate final price with tax and optional discount.
    
    Parameters:
        amount (float): Base price
        tax_rate (float): Tax rate (default 18% = 0.18)
        discount (float): Discount amount (default 0)
    
    Returns:
        float: Final price after tax and discount
    """
    taxed_price = amount + (amount * tax_rate)
    final_price = taxed_price - discount
    return round(final_price, 2)

print(calculate_price(1000))             # 1180.0 (with 18% tax, no discount)
print(calculate_price(1000, 0.05))       # 1050.0 (with 5% tax)
print(calculate_price(1000, 0.18, 100))  # 1080.0 (18% tax, ₹100 discount)


# =============================================================================
# 5. KEYWORD ARGUMENTS
# =============================================================================

# You can pass arguments by name — this allows any order
# and makes the code more readable

def create_email(to, subject, body, cc="", urgent=False):
    """Create an email with the given details."""
    print(f"To: {to}")
    print(f"Subject: {'🔴 URGENT: ' if urgent else ''}{subject}")
    if cc:
        print(f"CC: {cc}")
    print(f"Body: {body}")
    print("-" * 40)

# Using keyword arguments — notice the order is different from definition
create_email(
    subject="Meeting Tomorrow",
    to="boss@company.com",
    body="Let's meet at 10 AM.",
    urgent=True
)

# Mixing positional and keyword arguments
# Rule: positional arguments must come BEFORE keyword arguments
create_email(
    "friend@email.com",              # positional: goes to 'to'
    "Weekend Plans",                  # positional: goes to 'subject'
    body="Let's go hiking!",         # keyword
    cc="another_friend@email.com"    # keyword
)


# =============================================================================
# 6. VARIABLE SCOPE (LOCAL vs GLOBAL)
# =============================================================================

# Variables defined outside functions are GLOBAL
# Variables defined inside functions are LOCAL

message = "I am global"   # Global variable

def show_scope():
    """Demonstrate variable scope."""
    local_message = "I am local"    # Local variable
    print(message)                   # ✅ Can access global variable
    print(local_message)             # ✅ Can access local variable

show_scope()
print(message)              # ✅ Can access global variable
# print(local_message)      # ❌ NameError! local_message doesn't exist here

# Local variables with the same name as global variables
# create a NEW local variable — they don't affect the global one
name = "Global Alice"

def change_name():
    """This creates a LOCAL variable, doesn't change the global one."""
    name = "Local Bob"      # This is a NEW local variable
    print(f"Inside function: {name}")

change_name()                       # Output: Inside function: Local Bob
print(f"Outside function: {name}")  # Output: Outside function: Global Alice

# Using the 'global' keyword to modify a global variable
counter = 0

def increment():
    """Modify the global counter."""
    global counter     # Tell Python we mean the GLOBAL counter
    counter += 1

print(f"Before: {counter}")    # 0
increment()
increment()
increment()
print(f"After: {counter}")     # 3

# ⚠️ Best practice: Avoid 'global'. Instead, pass and return values:
def increment_value(current_count):
    """Better approach: take a value, return the new value."""
    return current_count + 1

count = 0
count = increment_value(count)   # count is now 1
count = increment_value(count)   # count is now 2
print(f"Count: {count}")         # Output: Count: 2


# =============================================================================
# 7. DOCSTRINGS
# =============================================================================

# Docstrings document what a function does, its parameters, and return value
# They're enclosed in triple quotes and placed as the FIRST line of the function

def calculate_bmi(weight_kg, height_m):
    """
    Calculate Body Mass Index (BMI).

    BMI is a measure of body fat based on height and weight.
    Formula: BMI = weight / (height ^ 2)

    Parameters:
        weight_kg (float): Weight in kilograms.
        height_m (float): Height in meters.

    Returns:
        float: The calculated BMI value.

    Examples:
        >>> calculate_bmi(70, 1.75)
        22.86
        >>> calculate_bmi(90, 1.80)
        27.78
    """
    bmi = weight_kg / (height_m ** 2)
    return round(bmi, 2)

# You can access a function's docstring:
print(calculate_bmi.__doc__)    # Prints the docstring
# help(calculate_bmi)           # Shows formatted help (uncomment to try)

bmi = calculate_bmi(70, 1.75)
print(f"BMI: {bmi}")            # Output: BMI: 22.86


# =============================================================================
# 8. MULTIPLE RETURN VALUES
# =============================================================================

# Python can return multiple values — they're packed into a tuple

def get_circle_properties(radius):
    """
    Calculate properties of a circle.

    Parameters:
        radius (float): The radius of the circle.

    Returns:
        tuple: (circumference, area) of the circle.
    """
    import math
    circumference = 2 * math.pi * radius
    area = math.pi * radius ** 2
    return round(circumference, 2), round(area, 2)

# Unpack into separate variables
circ, area = get_circle_properties(5)
print(f"Circumference: {circ}")   # Circumference: 31.42
print(f"Area: {area}")            # Area: 78.54

# You can also receive as a single tuple
result = get_circle_properties(5)
print(f"Result tuple: {result}")   # (31.42, 78.54)
print(f"Circumference: {result[0]}, Area: {result[1]}")

# Another example: returning min, max, and average
def analyze_numbers(numbers):
    """
    Analyze a list of numbers.

    Returns:
        tuple: (minimum, maximum, average, total)
    """
    minimum = min(numbers)
    maximum = max(numbers)
    total = sum(numbers)
    average = total / len(numbers)
    return minimum, maximum, round(average, 2), total

scores = [85, 92, 78, 95, 88, 71, 99]
low, high, avg, total = analyze_numbers(scores)
print(f"Lowest: {low}, Highest: {high}, Average: {avg}, Total: {total}")
# Output: Lowest: 71, Highest: 99, Average: 86.86, Total: 608


# =============================================================================
# 9. PRACTICAL EXAMPLES — PUTTING IT ALL TOGETHER
# =============================================================================

# --- Example: Grade Calculator ---
def calculate_grade(marks):
    """
    Determine the grade based on marks.

    Parameters:
        marks (float): The marks obtained (0-100).

    Returns:
        str: The grade (A+, A, B, C, D, or F).
    """
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"

# Test the grade calculator
test_marks = [95, 82, 73, 61, 45, 55]
for m in test_marks:
    print(f"Marks: {m} → Grade: {calculate_grade(m)}")

print()

# --- Example: Password Validator ---
def validate_password(password, min_length=8):
    """
    Check if a password meets basic security requirements.

    Parameters:
        password (str): The password to validate.
        min_length (int): Minimum required length (default: 8).

    Returns:
        tuple: (is_valid, list_of_issues)
    """
    issues = []

    if len(password) < min_length:
        issues.append(f"Too short (minimum {min_length} characters)")
    if not any(c.isupper() for c in password):
        issues.append("No uppercase letter")
    if not any(c.islower() for c in password):
        issues.append("No lowercase letter")
    if not any(c.isdigit() for c in password):
        issues.append("No digit")
    if not any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password):
        issues.append("No special character")

    is_valid = len(issues) == 0
    return is_valid, issues

# Test the password validator
passwords = ["hello", "Hello123", "Hello@123", "H3llo!World"]
for pwd in passwords:
    valid, problems = validate_password(pwd)
    status = "✅ Strong" if valid else "❌ Weak"
    print(f"Password '{pwd}': {status}")
    if problems:
        for problem in problems:
            print(f"   - {problem}")
    print()

# --- Example: Simple Text Statistics ---
def text_stats(text):
    """
    Calculate various statistics about a text.

    Parameters:
        text (str): The input text.

    Returns:
        dict: A dictionary with various statistics.
    """
    words = text.split()
    return {
        "characters": len(text),
        "characters_no_spaces": len(text.replace(" ", "")),
        "words": len(words),
        "sentences": text.count(".") + text.count("!") + text.count("?"),
        "average_word_length": round(sum(len(w) for w in words) / len(words), 1) if words else 0
    }

sample = "Python is amazing! It is easy to learn. Functions make code reusable."
stats = text_stats(sample)
print("Text Statistics:")
for key, value in stats.items():
    print(f"  {key}: {value}")


# =============================================================================
# 10. FUNCTIONS CALLING OTHER FUNCTIONS
# =============================================================================

# Functions can call other functions — this is how we build complex programs

def is_even(n):
    """Check if a number is even."""
    return n % 2 == 0

def is_positive(n):
    """Check if a number is positive."""
    return n > 0

def classify_number(n):
    """
    Classify a number using helper functions.

    Returns:
        str: Description of the number.
    """
    sign = "positive" if is_positive(n) else ("negative" if n < 0 else "zero")
    parity = "even" if is_even(n) else "odd"

    if n == 0:
        return "zero (even)"
    return f"{sign} {parity}"

# Test number classification
for num in [-3, -2, 0, 5, 8]:
    print(f"{num:>3} → {classify_number(num)}")


# =============================================================================
# 11. RECURSION (A function calling itself)
# =============================================================================

# A recursive function calls itself to solve smaller sub-problems
# Every recursive function needs a BASE CASE to stop the recursion

def factorial(n):
    """
    Calculate factorial using recursion.
    
    n! = n × (n-1) × (n-2) × ... × 1
    
    Base case: 0! = 1
    Recursive case: n! = n × (n-1)!
    """
    if n == 0 or n == 1:       # Base case — stops the recursion
        return 1
    return n * factorial(n - 1) # Recursive case — calls itself

# How it works for factorial(4):
# factorial(4) = 4 * factorial(3)
#              = 4 * 3 * factorial(2)
#              = 4 * 3 * 2 * factorial(1)
#              = 4 * 3 * 2 * 1
#              = 24

print(f"5! = {factorial(5)}")    # Output: 5! = 120

def countdown(n):
    """A simple recursive countdown."""
    if n <= 0:              # Base case
        print("Go!")
        return
    print(n)
    countdown(n - 1)       # Recursive call

countdown(5)  # Prints: 5, 4, 3, 2, 1, Go!
