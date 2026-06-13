# =============================================================================
# Phase 2: Variables and Data Types — Examples
# =============================================================================
# This file demonstrates:
#   - Creating and using variables
#   - Python's basic data types (int, float, str, bool)
#   - Naming conventions
#   - Type checking and type conversion
# =============================================================================


# -----------------------------------------------------------------------------
# Example 1: Creating Variables
# -----------------------------------------------------------------------------
# A variable stores a value. Use the = sign to assign a value to a variable.
# The variable name goes on the LEFT, the value goes on the RIGHT.

name = "John"
age = 25
height = 5.9
is_student = True

# Now let's print these variables:
print("--- Example 1: Creating Variables ---")
print(name)           # Output: John
print(age)            # Output: 25
print(height)         # Output: 5.9
print(is_student)     # Output: True
print()


# -----------------------------------------------------------------------------
# Example 2: Using Variables in print()
# -----------------------------------------------------------------------------
# You can combine text and variables in print() using commas.

print("--- Example 2: Using Variables in print() ---")
print("Name:", name)
print("Age:", age)
print("Height:", height, "feet")
print("Is a student?", is_student)
print()


# -----------------------------------------------------------------------------
# Example 3: Variable Naming Conventions
# -----------------------------------------------------------------------------
# Python convention: use snake_case (lowercase with underscores)

# ✅ Good variable names — descriptive and readable
first_name = "Alice"
last_name = "Johnson"
student_age = 20
total_price = 49.99
is_logged_in = False

# ✅ Constants — use ALL_CAPS for values that never change
PI = 3.14159
MAX_ATTEMPTS = 5
TAX_RATE = 0.18

# ❌ Bad variable names (avoid these):
# x = "Alice"          # Not descriptive — what does x mean?
# fn = "Alice"         # Too abbreviated — hard to understand
# myVariable = 20      # camelCase — not Pythonic
# 2nd_name = "Bob"     # ❌ ERROR: can't start with a number

print("--- Example 3: Naming Conventions ---")
print("First Name:", first_name)
print("Last Name:", last_name)
print("PI constant:", PI)
print("Tax Rate:", TAX_RATE)
print()


# -----------------------------------------------------------------------------
# Example 4: Integer (int) — Whole Numbers
# -----------------------------------------------------------------------------
# Integers are whole numbers without decimal points.

year = 2026
temperature = -5
population = 8000000000     # 8 billion
score = 0

print("--- Example 4: Integers ---")
print("Year:", year)
print("Temperature:", temperature, "°C")
print("World population:", population)

# Math with integers
sum_result = 10 + 3
difference = 10 - 3
product = 10 * 3
power = 2 ** 10         # 2 to the power of 10

print("10 + 3 =", sum_result)
print("10 - 3 =", difference)
print("10 * 3 =", product)
print("2 ^ 10 =", power)         # Output: 1024
print()


# -----------------------------------------------------------------------------
# Example 5: Float — Decimal Numbers
# -----------------------------------------------------------------------------
# Floats are numbers with decimal points.

pi = 3.14159
price = 9.99
weight = 68.5
negative_temp = -3.7

print("--- Example 5: Floats ---")
print("Pi:", pi)
print("Price: $", price)
print("Weight:", weight, "kg")

# Integer division vs float division
print("10 / 3 =", 10 / 3)       # Output: 3.3333... (float division)
print("10 // 3 =", 10 // 3)     # Output: 3 (floor/integer division)
print("10 % 3 =", 10 % 3)       # Output: 1 (remainder/modulo)
print()


# -----------------------------------------------------------------------------
# Example 6: String (str) — Text
# -----------------------------------------------------------------------------
# Strings are text — any characters enclosed in quotes.

greeting = "Hello, World!"
single_quoted = 'This also works!'
empty_string = ""                   # A string with no characters
number_as_string = "42"             # This is text, NOT a number!

print("--- Example 6: Strings ---")
print(greeting)
print("Length of greeting:", len(greeting))    # len() counts characters

# String concatenation (joining strings together)
first = "Alice"
last = "Johnson"
full_name = first + " " + last       # "Alice Johnson"
print("Full name:", full_name)

# String repetition
border = "=-" * 20
print(border)

# Strings with special characters
quote = "She said \"Hello!\" to everyone."
path = "C:\\Users\\Documents"
multiline = """This is line 1.
This is line 2.
This is line 3."""

print(quote)
print(path)
print(multiline)
print()


# -----------------------------------------------------------------------------
# Example 7: Boolean (bool) — True/False
# -----------------------------------------------------------------------------
# Booleans have only two values: True or False (case-sensitive!)

is_raining = False
is_adult = True
has_license = True
game_over = False

print("--- Example 7: Booleans ---")
print("Is it raining?", is_raining)
print("Is adult?", is_adult)

# Booleans from comparisons
x = 10
print("Is x > 5?", x > 5)         # Output: True
print("Is x == 20?", x == 20)     # Output: False
print("Is x != 10?", x != 10)     # Output: False

# Booleans act as numbers in math
print("True + True =", True + True)    # Output: 2
print("False + 10 =", False + 10)      # Output: 10
print()


# -----------------------------------------------------------------------------
# Example 8: Checking Types with type()
# -----------------------------------------------------------------------------
# The type() function tells you what type a variable or value is.

print("--- Example 8: Checking Types ---")
print("Type of name:", type(name))              # <class 'str'>
print("Type of age:", type(age))                # <class 'int'>
print("Type of height:", type(height))          # <class 'float'>
print("Type of is_student:", type(is_student))  # <class 'bool'>
print("Type of 42:", type(42))                  # <class 'int'>
print("Type of '42':", type("42"))              # <class 'str'>  ← this is text!
print()


# -----------------------------------------------------------------------------
# Example 9: Type Conversion (Casting)
# -----------------------------------------------------------------------------
# You can convert values between types.

print("--- Example 9: Type Conversion ---")

# String to Integer
age_str = "25"
age_int = int(age_str)          # Convert string "25" to integer 25
print("age_str:", age_str, type(age_str))     # str
print("age_int:", age_int, type(age_int))     # int

# Integer to Float
x = 5
x_float = float(x)             # Convert integer 5 to float 5.0
print("x:", x, "→ float:", x_float)

# Number to String
num = 100
num_str = str(num)              # Convert integer 100 to string "100"
print("num:", num, type(num))
print("num_str:", num_str, type(num_str))

# Float to Integer (truncates — removes decimal, does NOT round)
pi = 3.99
pi_int = int(pi)               # 3 (not 4!)
print("float(3.99) → int:", pi_int)

# Boolean conversions
print("int(True):", int(True))      # 1
print("int(False):", int(False))    # 0
print("bool(1):", bool(1))          # True
print("bool(0):", bool(0))          # False
print("bool(''):", bool(""))        # False (empty string = False)
print("bool('hi'):", bool("hi"))    # True (non-empty string = True)
print()


# -----------------------------------------------------------------------------
# Example 10: Reassigning Variables
# -----------------------------------------------------------------------------
# Variables can be changed at any time.

print("--- Example 10: Reassigning Variables ---")
score = 0
print("Starting score:", score)

score = 10
print("After assignment:", score)

score = score + 5      # Take current value (10), add 5, store result (15)
print("After adding 5:", score)

score = score * 2      # Take current value (15), multiply by 2, store (30)
print("After doubling:", score)
print()


# -----------------------------------------------------------------------------
# Example 11: Multiple Assignment
# -----------------------------------------------------------------------------
# Python has handy shortcuts for assigning variables.

print("--- Example 11: Multiple Assignment ---")

# Assign same value to multiple variables
x = y = z = 0
print("x:", x, "y:", y, "z:", z)

# Assign different values in one line
name, age, city = "Bob", 30, "London"
print("Name:", name, "Age:", age, "City:", city)

# Swap two variables — Python makes this easy!
a = 10
b = 20
print("Before swap: a =", a, ", b =", b)
a, b = b, a
print("After swap:  a =", a, ", b =", b)
print()


# -----------------------------------------------------------------------------
# Example 12: Practical Example — Student Profile
# -----------------------------------------------------------------------------
# Let's put it all together with a real-world example.

print("--- Example 12: Student Profile ---")

# Student information
student_name = "Priya Sharma"
student_age = 22
student_gpa = 3.75
student_major = "Computer Science"
is_graduating = True
credits_completed = 118

# Display the profile
print("=" * 40)
print("       STUDENT PROFILE")
print("=" * 40)
print("Name:", student_name)
print("Age:", student_age)
print("Major:", student_major)
print("GPA:", student_gpa)
print("Credits:", credits_completed)
print("Graduating?", is_graduating)
print("=" * 40)

# Do some calculations
years_until_30 = 30 - student_age
credits_remaining = 120 - credits_completed

print("Years until 30:", years_until_30)
print("Credits remaining:", credits_remaining)


# =============================================================================
# 🎉 Experiment with these examples! Change values, add your own variables,
# and see what happens.
# =============================================================================
