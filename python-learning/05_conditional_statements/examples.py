"""
Phase 5: Conditional Statements - Code Examples
================================================
This file contains well-commented examples demonstrating
all aspects of conditional statements in Python.
Run this file to see the output of each example.
"""

# ============================================================
# EXAMPLE 1: Basic if Statement
# ============================================================
# The simplest form — do something only if a condition is True.

print("=" * 50)
print("EXAMPLE 1: Basic if Statement")
print("=" * 50)

temperature = 35

# The code inside the if block runs ONLY when the condition is True
if temperature > 30:
    print(f"Temperature is {temperature}°C — It's hot outside!")
    print("Stay hydrated and wear sunscreen!")

# If the condition is False, nothing happens — the program moves on
if temperature < 0:
    print("It's freezing!")  # This won't print because 35 is not < 0

print()  # Blank line for readability


# ============================================================
# EXAMPLE 2: if-else Statement
# ============================================================
# Do one thing if True, another thing if False.

print("=" * 50)
print("EXAMPLE 2: if-else Statement")
print("=" * 50)

age = 18

if age >= 18:
    print(f"Age {age}: You are an adult. You can vote!")
else:
    print(f"Age {age}: You are a minor. You cannot vote yet.")

# Another example — checking even or odd
number = 7

if number % 2 == 0:  # % is the modulo operator — gives the remainder
    print(f"{number} is an even number.")
else:
    print(f"{number} is an odd number.")

print()


# ============================================================
# EXAMPLE 3: if-elif-else Statement
# ============================================================
# When there are multiple possible outcomes.

print("=" * 50)
print("EXAMPLE 3: if-elif-else (Grade Calculator)")
print("=" * 50)

score = 82

# Python checks from top to bottom and stops at the first True condition
if score >= 90:
    grade = "A"
    remark = "Outstanding!"
elif score >= 80:
    grade = "B"
    remark = "Great job!"
elif score >= 70:
    grade = "C" 
    remark = "Good, but room for improvement."
elif score >= 60:
    grade = "D"
    remark = "You need to study more."
else:
    grade = "F"
    remark = "Failed. Please see the teacher."

print(f"Score: {score}")
print(f"Grade: {grade}")
print(f"Remark: {remark}")

print()


# ============================================================
# EXAMPLE 4: Multiple elif — Day of the Week
# ============================================================

print("=" * 50)
print("EXAMPLE 4: Day of the Week")
print("=" * 50)

day_number = 3  # Let's say 1=Monday, 2=Tuesday, ... 7=Sunday

if day_number == 1:
    day_name = "Monday"
elif day_number == 2:
    day_name = "Tuesday"
elif day_number == 3:
    day_name = "Wednesday"
elif day_number == 4:
    day_name = "Thursday"
elif day_number == 5:
    day_name = "Friday"
elif day_number == 6:
    day_name = "Saturday"
elif day_number == 7:
    day_name = "Sunday"
else:
    day_name = "Invalid day number"

print(f"Day {day_number} is {day_name}")

print()


# ============================================================
# EXAMPLE 5: Logical Operators (and, or, not)
# ============================================================

print("=" * 50)
print("EXAMPLE 5: Logical Operators")
print("=" * 50)

age = 25
has_license = True
is_insured = True

# AND — both conditions must be True
if age >= 18 and has_license:
    print("You are allowed to drive.")

# OR — at least one condition must be True
has_cash = False
has_card = True

if has_cash or has_card:
    print("You can make a payment.")

# NOT — reverses the condition
is_banned = False

if not is_banned:
    print("Welcome to the platform!")

# Combining multiple operators
if age >= 18 and has_license and is_insured:
    print("You meet all requirements to rent a car.")

print()


# ============================================================
# EXAMPLE 6: Nested Conditions
# ============================================================
# An if inside another if — for multi-step decisions.

print("=" * 50)
print("EXAMPLE 6: Nested Conditions (Movie Theater)")
print("=" * 50)

has_ticket = True
age = 15
movie_rating = "R"  # R = Restricted (18+), PG = Parental Guidance, G = General

if has_ticket:
    print("Ticket verified ✓")
    if movie_rating == "R":
        if age >= 18:
            print("Welcome! Enjoy the R-rated movie.")
        else:
            print(f"Sorry, you're {age}. Must be 18+ for R-rated movies.")
    elif movie_rating == "PG":
        if age >= 13:
            print("Welcome! Enjoy the PG movie.")
        else:
            print("You need a parent or guardian for PG movies.")
    else:  # G-rated
        print("Welcome! This movie is suitable for all ages.")
else:
    print("You need to buy a ticket first!")

print()


# ============================================================
# EXAMPLE 7: Ternary (Conditional) Operator
# ============================================================
# A concise one-liner for simple if-else decisions.

print("=" * 50)
print("EXAMPLE 7: Ternary Operator")
print("=" * 50)

age = 20

# Traditional if-else:
if age >= 18:
    status = "Adult"
else:
    status = "Minor"
print(f"Traditional: {status}")

# Same thing with ternary operator:
# Syntax: value_if_true if condition else value_if_false
status = "Adult" if age >= 18 else "Minor"
print(f"Ternary:     {status}")

# More examples of ternary operator
number = -5
sign = "positive" if number > 0 else "negative or zero"
print(f"{number} is {sign}")

# Ternary in a print statement
score = 85
print(f"Result: {'Pass' if score >= 50 else 'Fail'}")

# Ternary for choosing values
temperature = 28
drink = "cold coffee" if temperature > 25 else "hot coffee"
print(f"Temperature {temperature}°C → I'll have {drink}")

print()


# ============================================================
# EXAMPLE 8: Comparison Operators
# ============================================================

print("=" * 50)
print("EXAMPLE 8: Comparison Operators")
print("=" * 50)

x = 10
y = 20

print(f"x = {x}, y = {y}")
print(f"x == y  →  {x == y}")   # Equal to? False
print(f"x != y  →  {x != y}")   # Not equal to? True
print(f"x > y   →  {x > y}")    # Greater than? False
print(f"x < y   →  {x < y}")    # Less than? True
print(f"x >= y  →  {x >= y}")   # Greater than or equal? False
print(f"x <= y  →  {x <= y}")   # Less than or equal? True

# Chained comparisons — a Python special feature!
age = 25
if 18 <= age <= 65:  # Same as: age >= 18 and age <= 65
    print(f"\nAge {age} is in the working age range (18-65).")

print()


# ============================================================
# EXAMPLE 9: Truthy and Falsy Values
# ============================================================

print("=" * 50)
print("EXAMPLE 9: Truthy and Falsy Values")
print("=" * 50)

# These are all FALSY — treated as False in conditions:
falsy_values = [False, 0, 0.0, "", [], (), {}, None]

print("Falsy values:")
for value in falsy_values:
    if not value:  # This will be True for all falsy values
        print(f"  {repr(value):10} is falsy")

print()

# Practical use — checking if a string is empty
username = ""
if username:
    print(f"Hello, {username}!")
else:
    print("Username is empty — please enter a name.")

# Checking if a list has items
shopping_list = ["milk", "bread"]
if shopping_list:  # True because the list is not empty
    print(f"You have {len(shopping_list)} items to buy.")

print()


# ============================================================
# EXAMPLE 10: Real-World Example — Simple ATM
# ============================================================

print("=" * 50)
print("EXAMPLE 10: Simple ATM System")
print("=" * 50)

balance = 5000
pin = "1234"

# Simulating user input (in real code, you'd use input())
entered_pin = "1234"
withdrawal_amount = 1500

# Step 1: Verify PIN
if entered_pin == pin:
    print("PIN verified ✓")

    # Step 2: Check withdrawal amount
    if withdrawal_amount <= 0:
        print("Invalid amount. Must be greater than 0.")
    elif withdrawal_amount > balance:
        print(f"Insufficient funds. Your balance is ₹{balance}")
    elif withdrawal_amount > 10000:
        print("Daily withdrawal limit is ₹10,000")
    else:
        balance -= withdrawal_amount  # Deduct the amount
        print(f"Dispensing ₹{withdrawal_amount}...")
        print(f"Remaining balance: ₹{balance}")
else:
    print("Incorrect PIN! Access denied.")

print()


# ============================================================
# EXAMPLE 11: Membership/Identity Operators in Conditions
# ============================================================

print("=" * 50)
print("EXAMPLE 11: 'in' and 'is' Operators")
print("=" * 50)

# 'in' — checks if a value exists in a sequence
fruits = ["apple", "banana", "cherry", "mango"]
search = "banana"

if search in fruits:
    print(f"Yes, '{search}' is in the fruit list!")
else:
    print(f"No, '{search}' is not in the list.")

# 'in' with strings — checks if a substring exists
email = "user@example.com"
if "@" in email and "." in email:
    print(f"'{email}' looks like a valid email format.")

# 'is' — checks identity (if two variables point to the same object)
a = None
if a is None:
    print("Variable 'a' is None (has no value assigned).")

# 'is not'
b = 42
if b is not None:
    print(f"Variable 'b' has a value: {b}")

print()

print("=" * 50)
print("End of Examples! Now try the exercises.")
print("=" * 50)
