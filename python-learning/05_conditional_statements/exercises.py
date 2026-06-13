"""
Phase 5: Conditional Statements - Exercises
============================================
Complete each exercise by replacing the 'pass' statements
and '...' placeholders with your own code.

Test your solutions by running this file:
    python exercises.py

Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Challenging
"""


# ============================================================
# EXERCISE 1: Voting Eligibility Checker ⭐
# ============================================================
# Ask the user for their age and tell them if they are
# eligible to vote (age 18 or above).
#
# Expected behavior:
#   Input:  Enter your age: 20
#   Output: You are eligible to vote!
#
#   Input:  Enter your age: 16
#   Output: You are not eligible to vote. You have to wait 2 more years.
#
# Hint: Use int() to convert the input to a number.
#       To calculate years remaining: 18 - age

def voting_eligibility():
    print("--- Voting Eligibility Checker ---")
    # Step 1: Ask the user for their age (convert to int)
    # Step 2: If age >= 18, print they are eligible
    # Step 3: Else, print they are not eligible and show years remaining
    pass


# ============================================================
# EXERCISE 2: Largest of Three Numbers ⭐
# ============================================================
# Take three numbers from the user and find the largest one.
#
# Expected behavior:
#   Input:  Enter number 1: 25
#           Enter number 2: 67
#           Enter number 3: 43
#   Output: The largest number is 67
#
# Hint: Compare pairs of numbers using if-elif-else.
#       Or use nested conditions: if a > b, then compare a with c.

def largest_of_three():
    print("--- Largest of Three Numbers ---")
    # Step 1: Get three numbers from the user (convert to int or float)
    # Step 2: Compare them to find the largest
    # Step 3: Print the largest number
    pass


# ============================================================
# EXERCISE 3: BMI Classification ⭐⭐
# ============================================================
# Calculate BMI and classify it into categories.
#
# BMI Formula: weight (kg) / (height in meters) ** 2
#
# Categories:
#   BMI < 18.5       → Underweight
#   18.5 <= BMI < 25 → Normal weight
#   25 <= BMI < 30   → Overweight
#   BMI >= 30        → Obese
#
# Expected behavior:
#   Input:  Enter weight in kg: 70
#           Enter height in meters: 1.75
#   Output: Your BMI is 22.86
#           Category: Normal weight
#
# Hint: Use if-elif-else chain. Round BMI to 2 decimal places
#       using round(bmi, 2).

def bmi_calculator():
    print("--- BMI Calculator ---")
    # Step 1: Get weight (kg) and height (meters) from the user
    # Step 2: Calculate BMI = weight / height ** 2
    # Step 3: Classify using if-elif-else
    # Step 4: Print the BMI value and category
    pass


# ============================================================
# EXERCISE 4: Traffic Light System ⭐⭐
# ============================================================
# Simulate a traffic light system. Ask the user for the light
# color and tell them what to do.
#
# Rules:
#   "red"    → Stop! Do not cross.
#   "yellow" → Caution! Slow down.
#   "green"  → Go! You may cross.
#   anything else → Invalid traffic light color!
#
# Make it case-insensitive (accept "RED", "Red", "red", etc.)
#
# Hint: Use .lower() to convert the input to lowercase before comparing.

def traffic_light():
    print("--- Traffic Light System ---")
    # Step 1: Get the light color from the user
    # Step 2: Convert to lowercase for case-insensitive comparison
    # Step 3: Use if-elif-else to determine the action
    pass


# ============================================================
# EXERCISE 5: Ticket Pricing by Age ⭐⭐
# ============================================================
# A movie theater charges different prices based on age:
#
#   Age 0-4    → Free (₹0)
#   Age 5-12   → Child ticket (₹100)
#   Age 13-17  → Teen ticket (₹200)
#   Age 18-59  → Adult ticket (₹300)
#   Age 60+    → Senior ticket (₹150)
#
# Also: If it's a weekend (ask the user), add ₹50 surcharge.
#
# Expected behavior:
#   Input:  Enter your age: 25
#           Is it a weekend? (yes/no): yes
#   Output: Ticket type: Adult
#           Base price: ₹300
#           Weekend surcharge: ₹50
#           Total: ₹350
#
# Hint: First determine the base price using if-elif-else.
#       Then check if it's a weekend and add the surcharge.

def ticket_pricing():
    print("--- Movie Ticket Pricing ---")
    # Step 1: Get age from the user
    # Step 2: Determine ticket type and base price using if-elif-else
    # Step 3: Ask if it's a weekend
    # Step 4: Add surcharge if weekend
    # Step 5: Print the ticket type, base price, surcharge (if any), and total
    pass


# ============================================================
# EXERCISE 6: Simple Calculator ⭐⭐
# ============================================================
# Build a calculator that takes two numbers and an operator
# (+, -, *, /) and performs the operation.
#
# Handle division by zero!
#
# Expected behavior:
#   Input:  Enter first number: 10
#           Enter operator (+, -, *, /): /
#           Enter second number: 3
#   Output: 10 / 3 = 3.3333
#
#   Input:  Enter first number: 10
#           Enter operator (+, -, *, /): /
#           Enter second number: 0
#   Output: Error: Cannot divide by zero!
#
# Hint: Use if-elif-else to check the operator.
#       For division, add a nested check for zero.

def simple_calculator():
    print("--- Simple Calculator ---")
    # Step 1: Get two numbers and an operator from the user
    # Step 2: Use if-elif-else to perform the correct operation
    # Step 3: Handle division by zero
    # Step 4: Handle invalid operators
    # Step 5: Print the result
    pass


# ============================================================
# EXERCISE 7: Grade with Attendance Check ⭐⭐⭐
# ============================================================
# A student's final result depends on BOTH their score AND attendance:
#
# Score-based grade:
#   90-100 → A
#   80-89  → B
#   70-79  → C
#   60-69  → D
#   Below 60 → F
#
# Attendance rules:
#   - If attendance < 75%, the student gets "Detained"
#     regardless of their score (they cannot pass).
#   - If attendance is 75-85%, they get a warning but
#     their grade stands.
#   - If attendance > 85%, no issues.
#
# Expected behavior:
#   Input:  Enter score (0-100): 88
#           Enter attendance percentage: 60
#   Output: Grade: B
#           Status: DETAINED (Attendance below 75%)
#
# Hint: Check attendance first, then calculate the grade.
#       Use nested conditions or combine with logical operators.

def grade_with_attendance():
    print("--- Grade with Attendance Check ---")
    # Step 1: Get score and attendance percentage from the user
    # Step 2: Determine the grade based on score
    # Step 3: Determine status based on attendance
    # Step 4: Print grade, attendance status, and final result
    pass


# ============================================================
# Run the exercises — uncomment the ones you want to test
# ============================================================
if __name__ == "__main__":
    # Uncomment one at a time to test your solutions:

    # voting_eligibility()
    # largest_of_three()
    # bmi_calculator()
    # traffic_light()
    # ticket_pricing()
    # simple_calculator()
    # grade_with_attendance()

    print("\nUncomment the exercises in the main block to test them!")
