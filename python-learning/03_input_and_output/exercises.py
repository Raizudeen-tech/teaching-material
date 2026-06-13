# =============================================================================
# Phase 3: Input and Output — Exercises
# =============================================================================
# Complete each exercise below. These are INTERACTIVE programs that use
# input() to get data from the user.
#
# Run this file: python3 exercises.py
# =============================================================================


# -----------------------------------------------------------------------------
# Exercise 1: Greeting Program (Easy)
# -----------------------------------------------------------------------------
# 1. Ask the user for their name.
# 2. Ask the user for their favorite programming language.
# 3. Print a greeting using an f-string.
#
# Example interaction:
#   Enter your name: Alice
#   Enter your favorite language: Python
#   Hello, Alice! I hear you love Python — great choice!

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 2: Simple Calculator — Sum of Two Numbers (Easy)
# -----------------------------------------------------------------------------
# 1. Ask the user to enter two numbers.
# 2. Convert them to floats.
# 3. Calculate and display their sum.
#
# Example interaction:
#   Enter first number: 15.5
#   Enter second number: 24.3
#   The sum of 15.5 and 24.3 is 39.8
#
# Hint: Use float(input(...)) to get decimal numbers.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 3: Area of a Rectangle (Easy)
# -----------------------------------------------------------------------------
# 1. Ask the user for the length and width of a rectangle.
# 2. Calculate the area (length × width).
# 3. Calculate the perimeter (2 × (length + width)).
# 4. Display the results using f-strings with 2 decimal places.
#
# Example interaction:
#   Enter length: 12.5
#   Enter width: 8.3
#   Area: 103.75
#   Perimeter: 41.60

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 4: Temperature Converter — Celsius to Fahrenheit (Easy)
# -----------------------------------------------------------------------------
# 1. Ask the user for a temperature in Celsius.
# 2. Convert it to Fahrenheit using the formula: F = (C × 9/5) + 32
# 3. Display the result with 1 decimal place.
#
# Example interaction:
#   Enter temperature in Celsius: 37
#   37.0°C = 98.6°F

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 5: Temperature Converter — Fahrenheit to Celsius (Easy)
# -----------------------------------------------------------------------------
# 1. Ask the user for a temperature in Fahrenheit.
# 2. Convert it to Celsius using the formula: C = (F - 32) × 5/9
# 3. Display the result with 1 decimal place.
#
# Example interaction:
#   Enter temperature in Fahrenheit: 98.6
#   98.6°F = 37.0°C

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 6: Age in Days Calculator (Medium)
# -----------------------------------------------------------------------------
# 1. Ask the user for their age in years.
# 2. Calculate their approximate age in:
#    - Months (age × 12)
#    - Weeks (age × 52)
#    - Days (age × 365)
#    - Hours (age × 365 × 24)
# 3. Display all results with commas for large numbers.
#
# Example interaction:
#   Enter your age in years: 25
#   You are approximately:
#     300 months old
#     1,300 weeks old
#     9,125 days old
#     219,000 hours old
#
# Hint: Use f"{value:,}" to add comma separators.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 7: Bill Splitter (Medium)
# -----------------------------------------------------------------------------
# 1. Ask the user for the total bill amount.
# 2. Ask for the number of people splitting the bill.
# 3. Ask for the tip percentage (e.g., 15, 18, 20).
# 4. Calculate the tip amount, total with tip, and each person's share.
# 5. Display everything formatted to 2 decimal places.
#
# Example interaction:
#   Enter total bill amount: $120.00
#   How many people? 4
#   Tip percentage: 18
#
#   Bill Summary:
#   Subtotal:      $120.00
#   Tip (18%):     $21.60
#   Total:         $141.60
#   Per person:    $35.40
#
# Hint: tip = bill * (tip_percent / 100)

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 8: Personal Details Form (Medium)
# -----------------------------------------------------------------------------
# Create an interactive form that asks the user for:
#   - Full name (string)
#   - Age (integer)
#   - Height in cm (float)
#   - City (string)
#
# Then display all the information in a nicely formatted card.
#
# Example interaction:
#   === Personal Details Form ===
#   Enter your full name: Alice Johnson
#   Enter your age: 25
#   Enter your height in cm: 165.5
#   Enter your city: New York
#
#   ================================
#        YOUR DETAILS
#   ================================
#   Name:   Alice Johnson
#   Age:    25 years
#   Height: 165.5 cm (5.43 ft)
#   City:   New York
#   ================================
#
# Hint: To convert cm to feet, divide by 30.48

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 9: Simple Interest Calculator (Medium)
# -----------------------------------------------------------------------------
# 1. Ask the user for the principal amount (initial money).
# 2. Ask for the annual interest rate (as a percentage, e.g., 5.5).
# 3. Ask for the number of years.
# 4. Calculate simple interest: SI = (principal × rate × time) / 100
# 5. Calculate total amount: total = principal + SI
# 6. Display everything formatted nicely.
#
# Example interaction:
#   Enter principal amount: $10000
#   Enter annual interest rate (%): 5.5
#   Enter time period (years): 3
#
#   --- Simple Interest Report ---
#   Principal:    $10,000.00
#   Rate:         5.5%
#   Time:         3 years
#   Interest:     $1,650.00
#   Total Amount: $11,650.00

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 10: Mad Libs Game (Harder)
# -----------------------------------------------------------------------------
# Create a Mad Libs game! Ask the user for:
#   - A noun
#   - An adjective
#   - A verb (past tense)
#   - An animal
#   - A food
#   - A number
#
# Then use their words to fill in a funny story using f-strings.
#
# Example interaction:
#   === MAD LIBS GAME ===
#   Enter a noun: spaceship
#   Enter an adjective: sparkly
#   Enter a verb (past tense): danced
#   Enter an animal: penguin
#   Enter a food: pizza
#   Enter a number: 42
#
#   --- YOUR STORY ---
#   Once upon a time, a sparkly penguin found a spaceship.
#   It danced around it 42 times and then ate some pizza.
#   The end!
#
# Hint: Be creative with your story template! The funnier, the better.

# YOUR CODE HERE


# =============================================================================
# 🎉 Great job! These interactive programs are the foundation of
# real-world applications. Check solutions.py for sample answers.
# =============================================================================
