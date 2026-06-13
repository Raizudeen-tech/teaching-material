# =============================================================================
# Phase 4: Operators — Examples
# =============================================================================
# This file demonstrates:
#   - Arithmetic operators (+, -, *, /, %, **, //)
#   - Comparison operators (==, !=, >, <, >=, <=)
#   - Logical operators (and, or, not)
#   - Assignment operators (+=, -=, *=, etc.)
#   - Operator precedence
# =============================================================================


# -----------------------------------------------------------------------------
# Example 1: Arithmetic Operators — The Basics
# -----------------------------------------------------------------------------
print("--- Example 1: Arithmetic Operators ---")

a = 15
b = 4

print(f"{a} + {b} = {a + b}")       # Addition: 19
print(f"{a} - {b} = {a - b}")       # Subtraction: 11
print(f"{a} * {b} = {a * b}")       # Multiplication: 60
print(f"{a} / {b} = {a / b}")       # Division: 3.75 (always returns float)
print(f"{a} % {b} = {a % b}")       # Modulus/Remainder: 3
print(f"{a} ** {b} = {a ** b}")     # Power: 50625 (15^4)
print(f"{a} // {b} = {a // b}")     # Floor Division: 3 (rounds down)
print()


# -----------------------------------------------------------------------------
# Example 2: Division — Regular vs Floor
# -----------------------------------------------------------------------------
print("--- Example 2: Division Types ---")

# Regular division (/) always returns a float
print(f"10 / 3 = {10 / 3}")          # 3.3333333333333335
print(f"10 / 2 = {10 / 2}")          # 5.0 (still a float!)

# Floor division (//) rounds DOWN to the nearest integer
print(f"10 // 3 = {10 // 3}")        # 3
print(f"10 // 2 = {10 // 2}")        # 5

# Be careful with negative numbers!
print(f"-10 // 3 = {-10 // 3}")      # -4 (rounds DOWN, not toward zero)
print(f"10 // -3 = {10 // -3}")      # -4
print()


# -----------------------------------------------------------------------------
# Example 3: Modulus (Remainder) — Super Useful!
# -----------------------------------------------------------------------------
print("--- Example 3: Modulus Operator ---")

# The % operator gives the remainder after division
print(f"10 % 3 = {10 % 3}")      # 1   (10 ÷ 3 = 3 remainder 1)
print(f"15 % 5 = {15 % 5}")      # 0   (15 ÷ 5 = 3 remainder 0)
print(f"17 % 4 = {17 % 4}")      # 1   (17 ÷ 4 = 4 remainder 1)

# Common use: checking even or odd
num = 42
print(f"\nIs {num} even? {num % 2 == 0}")      # True (42 is even)
print(f"Is {num} odd?  {num % 2 != 0}")        # False

num = 37
print(f"Is {num} even? {num % 2 == 0}")        # False (37 is odd)
print(f"Is {num} odd?  {num % 2 != 0}")        # True

# Another use: checking divisibility
print(f"\nIs 100 divisible by 25? {100 % 25 == 0}")  # True
print(f"Is 100 divisible by 30? {100 % 30 == 0}")    # False
print()


# -----------------------------------------------------------------------------
# Example 4: Exponentiation (Power)
# -----------------------------------------------------------------------------
print("--- Example 4: Power Operator ---")

print(f"2 ** 3 = {2 ** 3}")        # 8    (2 × 2 × 2)
print(f"5 ** 2 = {5 ** 2}")        # 25   (5 × 5)
print(f"10 ** 6 = {10 ** 6}")      # 1000000 (1 million)

# You can even do square roots!
print(f"√9 = {9 ** 0.5}")          # 3.0
print(f"√16 = {16 ** 0.5}")        # 4.0
print(f"√2 = {2 ** 0.5}")          # 1.4142135623730951
print()


# -----------------------------------------------------------------------------
# Example 5: Comparison Operators
# -----------------------------------------------------------------------------
print("--- Example 5: Comparison Operators ---")

x = 10
y = 20

print(f"{x} == {y} → {x == y}")     # False (10 is not equal to 20)
print(f"{x} != {y} → {x != y}")     # True  (10 is not equal to 20)
print(f"{x} > {y}  → {x > y}")      # False (10 is not greater than 20)
print(f"{x} < {y}  → {x < y}")      # True  (10 is less than 20)
print(f"{x} >= {y} → {x >= y}")     # False
print(f"{x} <= {y} → {x <= y}")     # True

# Comparing equal values
a = 5
b = 5
print(f"\n{a} == {b} → {a == b}")     # True
print(f"{a} >= {b} → {a >= b}")       # True (5 is equal to 5, so >= is True)
print(f"{a} <= {b} → {a <= b}")       # True
print()


# -----------------------------------------------------------------------------
# Example 6: Comparing Strings
# -----------------------------------------------------------------------------
print("--- Example 6: String Comparisons ---")

print(f'"hello" == "hello" → {"hello" == "hello"}')      # True
print(f'"Hello" == "hello" → {"Hello" == "hello"}')      # False — case matters!
print(f'"apple" < "banana" → {"apple" < "banana"}')      # True — alphabetical order
print(f'"a" < "z" → {"a" < "z"}')                        # True
print(f'"Z" < "a" → {"Z" < "a"}')                        # True — uppercase < lowercase
print()


# -----------------------------------------------------------------------------
# Example 7: Logical Operators — and, or, not
# -----------------------------------------------------------------------------
print("--- Example 7: Logical Operators ---")

# 'and' — Both conditions must be True
print("True and True  =", True and True)      # True
print("True and False =", True and False)      # False
print("False and True =", False and True)      # False
print("False and False =", False and False)    # False

print()

# 'or' — At least one condition must be True
print("True or True   =", True or True)        # True
print("True or False  =", True or False)       # True
print("False or True  =", False or True)       # True
print("False or False =", False or False)      # False

print()

# 'not' — Reverses True/False
print("not True  =", not True)                 # False
print("not False =", not False)                # True
print()


# -----------------------------------------------------------------------------
# Example 8: Logical Operators — Practical Examples
# -----------------------------------------------------------------------------
print("--- Example 8: Practical Logical Operators ---")

age = 25
has_license = True
has_insurance = True

# Can this person legally drive?
can_drive = age >= 18 and has_license
print(f"Age: {age}, License: {has_license}")
print(f"Can drive? {can_drive}")        # True

# Can they rent a car? (must be 21+ AND have license AND insurance)
can_rent = age >= 21 and has_license and has_insurance
print(f"Can rent a car? {can_rent}")    # True

# Student or senior discount?
is_student = True
is_senior = False
gets_discount = is_student or is_senior
print(f"Gets discount? {gets_discount}")  # True (is a student)

# Is NOT a teenager?
is_teenager = age >= 13 and age <= 19
is_not_teen = not is_teenager
print(f"Is a teenager? {is_teenager}")     # False
print(f"Is NOT a teen? {is_not_teen}")     # True
print()


# -----------------------------------------------------------------------------
# Example 9: Assignment Operators
# -----------------------------------------------------------------------------
print("--- Example 9: Assignment Operators ---")

# Start with a value
score = 100
print(f"Initial score: {score}")

# Add points
score += 25             # Same as: score = score + 25
print(f"After += 25: {score}")     # 125

# Subtract points
score -= 10             # Same as: score = score - 10
print(f"After -= 10: {score}")     # 115

# Multiply
score *= 2              # Same as: score = score * 2
print(f"After *= 2: {score}")      # 230

# Floor divide
score //= 3             # Same as: score = score // 3
print(f"After //= 3: {score}")     # 76

# Modulus
score %= 10             # Same as: score = score % 10
print(f"After %= 10: {score}")     # 6

# Power
score **= 3             # Same as: score = score ** 3
print(f"After **= 3: {score}")     # 216
print()


# -----------------------------------------------------------------------------
# Example 10: Operator Precedence (Order of Operations)
# -----------------------------------------------------------------------------
print("--- Example 10: Operator Precedence ---")

# Python follows PEMDAS/BODMAS:
# Parentheses → Exponents → Multiplication/Division → Addition/Subtraction

# Without parentheses — multiplication happens first
result1 = 2 + 3 * 4
print(f"2 + 3 * 4 = {result1}")           # 14 (not 20!)

# With parentheses — addition happens first
result2 = (2 + 3) * 4
print(f"(2 + 3) * 4 = {result2}")         # 20

# More complex example
result3 = 10 + 2 ** 3 * 3 - 1
# Step by step: 2**3=8, then 8*3=24, then 10+24=34, then 34-1=33
print(f"10 + 2 ** 3 * 3 - 1 = {result3}")  # 33

# Use parentheses to make intent clear
result4 = (10 + 2) ** (3 * 3 - 1)
print(f"(10 + 2) ** (3 * 3 - 1) = {result4}")  # 12 ** 8 = 429981696

# Comparison operators come after arithmetic
result5 = 5 + 3 > 2 * 3
# Step by step: 5+3=8, 2*3=6, 8 > 6 = True
print(f"5 + 3 > 2 * 3 = {result5}")        # True
print()


# -----------------------------------------------------------------------------
# Example 11: Combining Everything — Grade Checker
# -----------------------------------------------------------------------------
print("--- Example 11: Grade Checker ---")

score = 75

# Determine grade range using comparison and logical operators
is_A = score >= 90
is_B = score >= 80 and score < 90
is_C = score >= 70 and score < 80
is_D = score >= 60 and score < 70
is_F = score < 60

print(f"Score: {score}")
print(f"Is A (90+)?  {is_A}")
print(f"Is B (80-89)? {is_B}")
print(f"Is C (70-79)? {is_C}")
print(f"Is D (60-69)? {is_D}")
print(f"Is F (<60)?   {is_F}")

passed = score >= 60
print(f"Passed? {passed}")
print()


# -----------------------------------------------------------------------------
# Example 12: Real-World Calculations
# -----------------------------------------------------------------------------
print("--- Example 12: Real-World Calculations ---")

# Shopping discount
original_price = 250.00
discount_percent = 15
discount_amount = original_price * discount_percent / 100
sale_price = original_price - discount_amount

print(f"Original price:   ${original_price:.2f}")
print(f"Discount ({discount_percent}%):  -${discount_amount:.2f}")
print(f"Sale price:       ${sale_price:.2f}")

print()

# BMI Calculator
weight_kg = 70
height_m = 1.75
bmi = weight_kg / (height_m ** 2)

is_underweight = bmi < 18.5
is_normal = bmi >= 18.5 and bmi < 25
is_overweight = bmi >= 25

print(f"Weight: {weight_kg} kg, Height: {height_m} m")
print(f"BMI: {bmi:.1f}")
print(f"Underweight? {is_underweight}")
print(f"Normal?      {is_normal}")
print(f"Overweight?  {is_overweight}")

print()

# Tip calculator using assignment operators
bill = 85.50
tip_rate = 0.18
tip = bill * tip_rate
total = bill + tip

print(f"Bill:  ${bill:.2f}")
print(f"Tip:   ${tip:.2f} (18%)")
print(f"Total: ${total:.2f}")


# =============================================================================
# 🎉 Operators are the building blocks of all computations!
# Practice using different combinations to build intuition.
# =============================================================================
