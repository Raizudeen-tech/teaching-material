"""
Phase 5: Conditional Statements - Solutions
============================================
Full solutions to all exercises. Try to solve them yourself
before looking here!
"""


# ============================================================
# SOLUTION 1: Voting Eligibility Checker
# ============================================================

def voting_eligibility():
    print("--- Voting Eligibility Checker ---")
    age = int(input("Enter your age: "))

    if age >= 18:
        print("You are eligible to vote!")
    else:
        years_remaining = 18 - age
        print(f"You are not eligible to vote. You have to wait {years_remaining} more year(s).")


# ============================================================
# SOLUTION 2: Largest of Three Numbers
# ============================================================

def largest_of_three():
    print("--- Largest of Three Numbers ---")
    num1 = float(input("Enter number 1: "))
    num2 = float(input("Enter number 2: "))
    num3 = float(input("Enter number 3: "))

    if num1 >= num2 and num1 >= num3:
        largest = num1
    elif num2 >= num1 and num2 >= num3:
        largest = num2
    else:
        largest = num3

    print(f"The largest number is {largest}")


# ============================================================
# SOLUTION 3: BMI Classification
# ============================================================

def bmi_calculator():
    print("--- BMI Calculator ---")
    weight = float(input("Enter weight in kg: "))
    height = float(input("Enter height in meters: "))

    # Calculate BMI
    bmi = weight / (height ** 2)
    bmi = round(bmi, 2)

    # Classify
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal weight"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    print(f"Your BMI is {bmi}")
    print(f"Category: {category}")


# ============================================================
# SOLUTION 4: Traffic Light System
# ============================================================

def traffic_light():
    print("--- Traffic Light System ---")
    color = input("Enter the traffic light color: ").lower()

    if color == "red":
        print("Stop! Do not cross.")
    elif color == "yellow":
        print("Caution! Slow down.")
    elif color == "green":
        print("Go! You may cross.")
    else:
        print("Invalid traffic light color!")


# ============================================================
# SOLUTION 5: Ticket Pricing by Age
# ============================================================

def ticket_pricing():
    print("--- Movie Ticket Pricing ---")
    age = int(input("Enter your age: "))

    # Determine ticket type and base price
    if age < 0:
        print("Invalid age!")
        return
    elif age <= 4:
        ticket_type = "Free (Infant)"
        base_price = 0
    elif age <= 12:
        ticket_type = "Child"
        base_price = 100
    elif age <= 17:
        ticket_type = "Teen"
        base_price = 200
    elif age <= 59:
        ticket_type = "Adult"
        base_price = 300
    else:
        ticket_type = "Senior"
        base_price = 150

    # Check for weekend surcharge
    is_weekend = input("Is it a weekend? (yes/no): ").lower()
    surcharge = 50 if is_weekend == "yes" else 0
    total = base_price + surcharge

    # Print the result
    print(f"\nTicket type: {ticket_type}")
    print(f"Base price: ₹{base_price}")
    if surcharge > 0:
        print(f"Weekend surcharge: ₹{surcharge}")
    print(f"Total: ₹{total}")


# ============================================================
# SOLUTION 6: Simple Calculator
# ============================================================

def simple_calculator():
    print("--- Simple Calculator ---")
    num1 = float(input("Enter first number: "))
    operator = input("Enter operator (+, -, *, /): ")
    num2 = float(input("Enter second number: "))

    if operator == "+":
        result = num1 + num2
        print(f"{num1} + {num2} = {result}")
    elif operator == "-":
        result = num1 - num2
        print(f"{num1} - {num2} = {result}")
    elif operator == "*":
        result = num1 * num2
        print(f"{num1} * {num2} = {result}")
    elif operator == "/":
        if num2 == 0:
            print("Error: Cannot divide by zero!")
        else:
            result = num1 / num2
            print(f"{num1} / {num2} = {round(result, 4)}")
    else:
        print(f"Error: Invalid operator '{operator}'")


# ============================================================
# SOLUTION 7: Grade with Attendance Check
# ============================================================

def grade_with_attendance():
    print("--- Grade with Attendance Check ---")
    score = float(input("Enter score (0-100): "))
    attendance = float(input("Enter attendance percentage: "))

    # Validate inputs
    if score < 0 or score > 100:
        print("Invalid score! Must be between 0 and 100.")
        return
    if attendance < 0 or attendance > 100:
        print("Invalid attendance! Must be between 0 and 100.")
        return

    # Determine grade based on score
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"

    # Determine attendance status
    print(f"\nGrade: {grade}")
    print(f"Attendance: {attendance}%")

    if attendance < 75:
        print("Status: DETAINED (Attendance below 75%)")
        print("Result: FAIL — You must meet the attendance requirement.")
    elif attendance <= 85:
        print("Status: WARNING (Attendance is low)")
        if grade == "F":
            print("Result: FAIL")
        else:
            print(f"Result: PASS with grade {grade}")
            print("Note: Improve your attendance to avoid future issues.")
    else:
        print("Status: Good attendance ✓")
        if grade == "F":
            print("Result: FAIL")
        else:
            print(f"Result: PASS with grade {grade}")


# ============================================================
# Run the solutions — uncomment the ones you want to test
# ============================================================
if __name__ == "__main__":
    # Uncomment one at a time to test:

    # voting_eligibility()
    # largest_of_three()
    # bmi_calculator()
    # traffic_light()
    # ticket_pricing()
    # simple_calculator()
    # grade_with_attendance()

    print("Uncomment the solutions in the main block to test them!")
