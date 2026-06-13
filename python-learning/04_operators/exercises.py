# =============================================================================
# Phase 4: Operators — Exercises
# =============================================================================
# Complete each exercise below. These exercises combine operators with
# input/output from previous phases.
#
# Run this file: python3 exercises.py
# =============================================================================


# -----------------------------------------------------------------------------
# Exercise 1: Even or Odd Checker (Easy)
# -----------------------------------------------------------------------------
# 1. Ask the user to enter a whole number.
# 2. Check if the number is even or odd using the modulus operator (%).
# 3. Print whether the number is even or odd.
#
# Example interaction:
#   Enter a number: 7
#   7 is odd: True
#   7 is even: False
#
# Hint: A number is even if number % 2 == 0

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 2: Grade Calculator (Easy)
# -----------------------------------------------------------------------------
# 1. Ask the user to enter their score (0-100).
# 2. Using comparison operators, determine:
#    - Is it an A? (score >= 90)
#    - Is it a B? (score >= 80 AND score < 90)
#    - Is it a C? (score >= 70 AND score < 80)
#    - Is it a D? (score >= 60 AND score < 70)
#    - Is it an F? (score < 60)
#    - Did they pass? (score >= 60)
# 3. Print all the results.
#
# Example interaction:
#   Enter your score (0-100): 85
#   Score: 85
#   Grade A (90+): False
#   Grade B (80-89): True
#   Grade C (70-79): False
#   Grade D (60-69): False
#   Grade F (<60): False
#   Passed: True
#
# Hint: Use 'and' to check if a score is within a range.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 3: Simple Interest Calculator (Easy)
# -----------------------------------------------------------------------------
# 1. Ask the user for:
#    - Principal amount (float)
#    - Annual interest rate as percentage (float)
#    - Time in years (int)
# 2. Calculate Simple Interest: SI = (P × R × T) / 100
# 3. Calculate Total Amount: A = P + SI
# 4. Display everything formatted to 2 decimal places.
#
# Example interaction:
#   Enter principal amount: 5000
#   Enter interest rate (%): 8.5
#   Enter time (years): 3
#
#   Principal:    $5,000.00
#   Rate:         8.5%
#   Time:         3 years
#   Interest:     $1,275.00
#   Total Amount: $6,275.00

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 4: Positive, Negative, or Zero (Easy)
# -----------------------------------------------------------------------------
# 1. Ask the user to enter a number.
# 2. Using comparison operators, check:
#    - Is the number positive? (number > 0)
#    - Is the number negative? (number < 0)
#    - Is the number zero? (number == 0)
# 3. Print all three results.
#
# Example interaction:
#   Enter a number: -5
#   Is positive: False
#   Is negative: True
#   Is zero: False

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 5: Arithmetic Practice (Medium)
# -----------------------------------------------------------------------------
# 1. Ask the user for two numbers (as floats).
# 2. Perform ALL arithmetic operations on them:
#    Addition, Subtraction, Multiplication, Division,
#    Floor Division, Modulus, and Power.
# 3. Display the results in a neat table.
#
# Example interaction:
#   Enter first number: 17
#   Enter second number: 5
#
#   ===== RESULTS =====
#   17.0 + 5.0  = 22.0
#   17.0 - 5.0  = 12.0
#   17.0 * 5.0  = 85.0
#   17.0 / 5.0  = 3.4
#   17.0 // 5.0 = 3.0
#   17.0 % 5.0  = 2.0
#   17.0 ** 5.0 = 1419857.0

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 6: Discount Calculator (Medium)
# -----------------------------------------------------------------------------
# 1. Ask the user for:
#    - Original price of an item (float)
#    - Discount percentage (float)
# 2. Calculate the discount amount and final price.
# 3. Determine if the final price is under $50 (a "bargain").
# 4. Display everything.
#
# Example interaction:
#   Enter original price: $120
#   Enter discount percentage: 25
#
#   Original price: $120.00
#   Discount (25%): -$30.00
#   Final price:    $90.00
#   Is a bargain (under $50)? False

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 7: Eligibility Checker (Medium)
# -----------------------------------------------------------------------------
# 1. Ask the user for:
#    - Their age (int)
#    - Whether they have a license (yes/no → convert to boolean)
#    - Whether they have insurance (yes/no → convert to boolean)
# 2. Determine:
#    - Can drive? (age >= 18 AND has license)
#    - Can rent a car? (age >= 21 AND has license AND has insurance)
#    - Is a minor? (age < 18)
#    - Is a senior? (age >= 65)
#    - Gets a discount? (is a minor OR is a senior)
# 3. Display all results.
#
# Example interaction:
#   Enter your age: 25
#   Do you have a license? (yes/no): yes
#   Do you have insurance? (yes/no): yes
#
#   Can drive: True
#   Can rent a car: True
#   Is a minor: False
#   Is a senior: False
#   Gets age discount: False
#
# Hint: To convert "yes"/"no" to boolean:
#   has_license = input("...") == "yes"

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 8: Assignment Operators Practice (Medium)
# -----------------------------------------------------------------------------
# 1. Start with a variable 'value' set to 100.
# 2. Print the initial value.
# 3. Apply each assignment operator one at a time and print after each:
#    a) Add 50 (+=)
#    b) Subtract 30 (-=)
#    c) Multiply by 2 (*=)
#    d) Floor divide by 3 (//=)
#    e) Get remainder when divided by 7 (%=)
#    f) Raise to the power of 2 (**=)
# 4. Show the value after each step.
#
# Expected output:
#   Starting value: 100
#   After += 50:  150
#   After -= 30:  120
#   After *= 2:   240
#   After //= 3:  80
#   After %= 7:   3
#   After **= 2:  9

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 9: Time Converter (Medium)
# -----------------------------------------------------------------------------
# 1. Ask the user for a number of total seconds (integer).
# 2. Convert to hours, minutes, and remaining seconds.
# 3. Display the result.
#
# Example interaction:
#   Enter total seconds: 3725
#   3725 seconds = 1 hour(s), 2 minute(s), 5 second(s)
#
# Hint: Use // and % operators!
#   hours = total_seconds // 3600
#   remaining = total_seconds % 3600
#   minutes = remaining // 60
#   seconds = remaining % 60

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 10: Number Properties Analyzer (Harder)
# -----------------------------------------------------------------------------
# 1. Ask the user for a positive integer.
# 2. Analyze and display all of the following:
#    - Is it even or odd?
#    - Is it positive, negative, or zero?
#    - Is it divisible by 3?
#    - Is it divisible by 5?
#    - Is it divisible by both 3 AND 5?
#    - Is it divisible by 3 OR 5?
#    - Is it a perfect square? (Hint: check if int(n**0.5)**2 == n)
#    - The square of the number
#    - The cube of the number
#
# Example interaction:
#   Enter a positive integer: 15
#
#   === Number Analysis: 15 ===
#   Even: False
#   Odd: True
#   Positive: True
#   Divisible by 3: True
#   Divisible by 5: True
#   Divisible by 3 AND 5: True
#   Divisible by 3 OR 5: True
#   Perfect square: False
#   Square (15²): 225
#   Cube (15³): 3375

# YOUR CODE HERE


# =============================================================================
# 🎉 Excellent work! Operators are the tools you'll use in every program.
# Check solutions.py for sample answers.
# =============================================================================
