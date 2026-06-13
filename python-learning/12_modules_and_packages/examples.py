"""
Phase 12: Modules & Packages — Code Examples
===============================================
Learn how to use Python's built-in modules and create your own.
"""

# =============================================================================
# 1. DIFFERENT WAYS TO IMPORT
# =============================================================================

print("--- 1. Import methods ---")

# Method 1: import the entire module
import math
print(f"math.sqrt(25) = {math.sqrt(25)}")        # 5.0
print(f"math.pi = {math.pi}")                      # 3.14159...

# Method 2: import specific items from a module
from math import sqrt, ceil, floor
print(f"sqrt(49) = {sqrt(49)}")                    # 7.0
print(f"ceil(4.2) = {ceil(4.2)}")                  # 5
print(f"floor(4.8) = {floor(4.8)}")                # 4

# Method 3: import with an alias (nickname)
import datetime as dt
print(f"Today: {dt.date.today()}")

# Method 4: import specific item with alias
from math import factorial as fact
print(f"5! = {fact(5)}")                            # 120
print()


# =============================================================================
# 2. THE math MODULE
# =============================================================================

print("--- 2. math module ---")
import math

# Basic mathematical functions
print(f"Square root of 144: {math.sqrt(144)}")     # 12.0
print(f"2 raised to 10: {math.pow(2, 10)}")        # 1024.0
print(f"Absolute value of -7: {math.fabs(-7)}")    # 7.0

# Rounding
print(f"ceil(3.1) = {math.ceil(3.1)}")             # 4 (always rounds UP)
print(f"floor(3.9) = {math.floor(3.9)}")           # 3 (always rounds DOWN)

# Constants
print(f"Pi = {math.pi}")                            # 3.141592653589793
print(f"Euler's number (e) = {math.e}")             # 2.718281828459045

# Factorial
print(f"10! = {math.factorial(10)}")                # 3628800

# GCD (Greatest Common Divisor)
print(f"GCD of 48 and 18 = {math.gcd(48, 18)}")    # 6

# Logarithm
print(f"log2(256) = {math.log2(256)}")              # 8.0
print(f"log10(1000) = {math.log10(1000)}")          # 3.0

# Trigonometry (angles in radians)
angle_deg = 45
angle_rad = math.radians(angle_deg)
print(f"sin(45°) = {math.sin(angle_rad):.4f}")     # 0.7071
print(f"cos(45°) = {math.cos(angle_rad):.4f}")     # 0.7071

# Practical: Calculate the hypotenuse of a right triangle
a, b = 3, 4
hypotenuse = math.sqrt(a**2 + b**2)
print(f"Hypotenuse of 3-4 triangle: {hypotenuse}") # 5.0
# Or use the built-in function:
print(f"math.hypot(3, 4) = {math.hypot(3, 4)}")    # 5.0

print()


# =============================================================================
# 3. THE random MODULE
# =============================================================================

print("--- 3. random module ---")
import random

# randint(a, b) — random integer between a and b (inclusive)
print("Random integers (1-6, like a die):")
for _ in range(5):
    print(f"  🎲 {random.randint(1, 6)}", end="")
print()

# random() — random float between 0.0 and 1.0
print(f"Random float: {random.random():.4f}")

# uniform(a, b) — random float between a and b
print(f"Random float (1-100): {random.uniform(1, 100):.2f}")

# choice(sequence) — pick a random item
colors = ["Red", "Blue", "Green", "Yellow", "Purple"]
print(f"Random color: {random.choice(colors)}")

# choices(sequence, k=n) — pick n items (WITH replacement)
print(f"3 random colors (may repeat): {random.choices(colors, k=3)}")

# sample(sequence, k=n) — pick n items (WITHOUT replacement)
print(f"3 unique colors: {random.sample(colors, k=3)}")

# shuffle(list) — shuffle a list IN PLACE
deck = list(range(1, 11))
print(f"Before shuffle: {deck}")
random.shuffle(deck)
print(f"After shuffle:  {deck}")

# Practical: Simulate coin flips
flips = [random.choice(["Heads", "Tails"]) for _ in range(10)]
print(f"\n10 coin flips: {flips}")
print(f"Heads: {flips.count('Heads')}, Tails: {flips.count('Tails')}")

# Practical: Generate a random password
import string
chars = string.ascii_letters + string.digits + "!@#$%"
password = ''.join(random.choices(chars, k=12))
print(f"\nRandom password: {password}")

print()


# =============================================================================
# 4. THE datetime MODULE
# =============================================================================

print("--- 4. datetime module ---")
from datetime import date, time, datetime, timedelta

# Current date
today = date.today()
print(f"Today's date: {today}")                    # 2024-01-15
print(f"Year: {today.year}, Month: {today.month}, Day: {today.day}")
print(f"Day of week: {today.strftime('%A')}")      # Monday

# Current date and time
now = datetime.now()
print(f"\nCurrent datetime: {now}")
print(f"Formatted: {now.strftime('%d/%m/%Y %I:%M %p')}")  # 15/01/2024 02:30 PM

# Creating specific dates
birthday = date(2000, 5, 15)
print(f"\nBirthday: {birthday}")
print(f"Formatted: {birthday.strftime('%B %d, %Y')}")     # May 15, 2000

# Date arithmetic with timedelta
print(f"\n--- Date arithmetic ---")
tomorrow = today + timedelta(days=1)
yesterday = today - timedelta(days=1)
next_week = today + timedelta(weeks=1)
print(f"Yesterday: {yesterday}")
print(f"Tomorrow:  {tomorrow}")
print(f"Next week: {next_week}")

# Difference between dates
new_year = date(today.year + 1, 1, 1)
days_until = (new_year - today).days
print(f"\nDays until New Year: {days_until}")

# Calculate age
birth_date = date(2000, 5, 15)
age_days = (today - birth_date).days
age_years = age_days // 365
print(f"Age (approx): {age_years} years ({age_days} days)")

# Parsing a date from a string
date_string = "25/12/2024"
parsed_date = datetime.strptime(date_string, "%d/%m/%Y")
print(f"\nParsed '{date_string}' → {parsed_date.date()}")
print(f"Day of week: {parsed_date.strftime('%A')}")  # What day is Christmas?

# Common format codes reference
print("\n--- Format code examples ---")
print(f"  %Y → {now.strftime('%Y')}  (4-digit year)")
print(f"  %m → {now.strftime('%m')}  (month 01-12)")
print(f"  %d → {now.strftime('%d')}  (day 01-31)")
print(f"  %H → {now.strftime('%H')}  (hour 00-23)")
print(f"  %I → {now.strftime('%I')}  (hour 01-12)")
print(f"  %M → {now.strftime('%M')}  (minute)")
print(f"  %p → {now.strftime('%p')}  (AM/PM)")
print(f"  %A → {now.strftime('%A')}  (weekday)")
print(f"  %B → {now.strftime('%B')}  (month name)")

print()


# =============================================================================
# 5. THE os MODULE
# =============================================================================

print("--- 5. os module ---")
import os

# Current working directory
print(f"Current directory: {os.getcwd()}")

# List files in current directory
print(f"\nFiles in current directory:")
for item in sorted(os.listdir(".")):
    # Show type (file or directory)
    item_type = "📁" if os.path.isdir(item) else "📄"
    print(f"  {item_type} {item}")

# Path operations
print(f"\n--- Path operations ---")
sample_path = os.path.join("home", "user", "documents", "file.txt")
print(f"Joined path: {sample_path}")
print(f"Base name: {os.path.basename(sample_path)}")     # file.txt
print(f"Directory: {os.path.dirname(sample_path)}")       # home/user/documents

name, ext = os.path.splitext("report.pdf")
print(f"Name: '{name}', Extension: '{ext}'")

# Check existence
print(f"\n--- Checking paths ---")
print(f"Does '.' exist? {os.path.exists('.')}")
print(f"Is '.' a directory? {os.path.isdir('.')}")

# Environment variables
print(f"\n--- Environment ---")
print(f"HOME: {os.environ.get('HOME', 'Not set')}")
print(f"USER: {os.environ.get('USER', 'Not set')}")

# Get terminal size (for fun)
try:
    terminal_size = os.get_terminal_size()
    print(f"Terminal size: {terminal_size.columns} x {terminal_size.lines}")
except OSError:
    print("Terminal size: not available")

print()


# =============================================================================
# 6. THE string MODULE
# =============================================================================

print("--- 6. string module ---")
import string

print(f"Lowercase letters: {string.ascii_lowercase}")
print(f"Uppercase letters: {string.ascii_uppercase}")
print(f"All letters:       {string.ascii_letters[:26]}...")
print(f"Digits:            {string.digits}")
print(f"Punctuation:       {string.punctuation}")

# Practical: Check if a string contains only valid characters
def is_valid_username(username):
    """Check if username contains only letters, digits, and underscores."""
    valid_chars = string.ascii_letters + string.digits + "_"
    return all(c in valid_chars for c in username)

test_names = ["alice_123", "bob@home", "charlie", "user name"]
for name in test_names:
    status = "✅ Valid" if is_valid_username(name) else "❌ Invalid"
    print(f"  '{name}': {status}")

print()


# =============================================================================
# 7. CREATING YOUR OWN MODULE
# =============================================================================

print("--- 7. Creating your own module ---")

# Let's create a helper module file
module_code = '''"""
my_helpers.py — A custom helper module
"""

def greet(name):
    """Return a greeting message."""
    return f"Hello, {name}! Welcome!"

def add(a, b):
    """Add two numbers."""
    return a + b

def is_even(n):
    """Check if a number is even."""
    return n % 2 == 0

PI = 3.14159
APP_NAME = "My Python App"

# This code only runs when my_helpers.py is executed directly,
# NOT when it's imported as a module
if __name__ == "__main__":
    print("Testing my_helpers module:")
    print(greet("Test User"))
    print(f"add(3, 5) = {add(3, 5)}")
    print(f"is_even(4) = {is_even(4)}")
    print(f"PI = {PI}")
'''

# Write the module file
with open("my_helpers.py", "w") as f:
    f.write(module_code)

print("Created 'my_helpers.py' module!")

# Now import and use it
import my_helpers

print(f"  {my_helpers.greet('Alice')}")
print(f"  add(10, 20) = {my_helpers.add(10, 20)}")
print(f"  is_even(7) = {my_helpers.is_even(7)}")
print(f"  PI = {my_helpers.PI}")
print(f"  APP_NAME = {my_helpers.APP_NAME}")

# Using dir() to see what's in the module
print(f"\n  Items in my_helpers: {[x for x in dir(my_helpers) if not x.startswith('_')]}")

# Clean up
os.remove("my_helpers.py")
print()


# =============================================================================
# 8. __name__ == "__main__" PATTERN
# =============================================================================

print("--- 8. __name__ == '__main__' pattern ---")

# When this file runs directly, __name__ is "__main__"
print(f"  Current __name__: {__name__}")

# When a module is imported, its __name__ is the module name
# For example, if we import math:
print(f"  math.__name__: {math.__name__}")      # "math"
print(f"  random.__name__: {random.__name__}")   # "random"

# The pattern:
# if __name__ == "__main__":
#     # This code runs ONLY when the file is executed directly
#     # NOT when imported as a module
#     run_tests()
#     main()

print("  This pattern lets you include test code in your modules")
print("  that won't run when the module is imported elsewhere.")
print()


# =============================================================================
# 9. PRACTICAL: COMBINING MODULES
# =============================================================================

print("--- 9. Practical: Combining modules ---")

# Generate a random quiz question using math and random

def generate_math_quiz(num_questions=5):
    """Generate random math quiz questions using math and random modules."""
    operations = [
        ("+", lambda a, b: a + b),
        ("-", lambda a, b: a - b),
        ("×", lambda a, b: a * b),
    ]
    
    print(f"\n  📝 Math Quiz ({num_questions} questions)")
    print("  " + "=" * 35)
    
    score = 0
    for i in range(1, num_questions + 1):
        a = random.randint(1, 20)
        b = random.randint(1, 20)
        op_symbol, op_func = random.choice(operations)
        correct_answer = op_func(a, b)
        
        # For demo, we'll just show the answer
        print(f"  Q{i}: {a} {op_symbol} {b} = {correct_answer}")
    
    print()

generate_math_quiz(5)


# =============================================================================
# 10. USEFUL dir() AND help() FUNCTIONS
# =============================================================================

print("--- 10. Exploring modules with dir() and help() ---")

# dir() lists all names defined in a module
print("Items in the 'math' module (non-private):")
math_items = [item for item in dir(math) if not item.startswith("_")]
# Print in columns for readability
for i in range(0, len(math_items), 4):
    row = math_items[i:i+4]
    print("  " + "  ".join(f"{item:<15}" for item in row))

print("\n  💡 Tip: Use help(math.sqrt) in the Python REPL to learn about any function!")
print("  💡 Tip: Use dir(module) to see what's available in any module!")

print("\nAll examples completed! ✅")
