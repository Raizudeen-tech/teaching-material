# =============================================================================
# Phase 3: Input and Output — Solutions
# =============================================================================
# These are sample solutions. Your answers may differ and still be correct!
# =============================================================================


# -----------------------------------------------------------------------------
# Exercise 1: Greeting Program
# -----------------------------------------------------------------------------
name = input("Enter your name: ")
language = input("Enter your favorite language: ")
print(f"Hello, {name}! I hear you love {language} — great choice!")
print()


# -----------------------------------------------------------------------------
# Exercise 2: Simple Calculator — Sum of Two Numbers
# -----------------------------------------------------------------------------
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
total = num1 + num2
print(f"The sum of {num1} and {num2} is {total}")
print()


# -----------------------------------------------------------------------------
# Exercise 3: Area of a Rectangle
# -----------------------------------------------------------------------------
length = float(input("Enter length: "))
width = float(input("Enter width: "))

area = length * width
perimeter = 2 * (length + width)

print(f"Area: {area:.2f}")
print(f"Perimeter: {perimeter:.2f}")
print()


# -----------------------------------------------------------------------------
# Exercise 4: Temperature Converter — Celsius to Fahrenheit
# -----------------------------------------------------------------------------
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print(f"{celsius}°C = {fahrenheit:.1f}°F")
print()


# -----------------------------------------------------------------------------
# Exercise 5: Temperature Converter — Fahrenheit to Celsius
# -----------------------------------------------------------------------------
fahrenheit = float(input("Enter temperature in Fahrenheit: "))
celsius = (fahrenheit - 32) * 5/9
print(f"{fahrenheit}°F = {celsius:.1f}°C")
print()


# -----------------------------------------------------------------------------
# Exercise 6: Age in Days Calculator
# -----------------------------------------------------------------------------
age = int(input("Enter your age in years: "))

months = age * 12
weeks = age * 52
days = age * 365
hours = age * 365 * 24

print("You are approximately:")
print(f"  {months:,} months old")
print(f"  {weeks:,} weeks old")
print(f"  {days:,} days old")
print(f"  {hours:,} hours old")
print()


# -----------------------------------------------------------------------------
# Exercise 7: Bill Splitter
# -----------------------------------------------------------------------------
bill = float(input("Enter total bill amount: $"))
people = int(input("How many people? "))
tip_percent = float(input("Tip percentage: "))

tip_amount = bill * (tip_percent / 100)
total_with_tip = bill + tip_amount
per_person = total_with_tip / people

print(f"\nBill Summary:")
print(f"Subtotal:      ${bill:.2f}")
print(f"Tip ({tip_percent:.0f}%):     ${tip_amount:.2f}")
print(f"Total:         ${total_with_tip:.2f}")
print(f"Per person:    ${per_person:.2f}")
print()


# -----------------------------------------------------------------------------
# Exercise 8: Personal Details Form
# -----------------------------------------------------------------------------
print("=== Personal Details Form ===")
full_name = input("Enter your full name: ")
age = int(input("Enter your age: "))
height_cm = float(input("Enter your height in cm: "))
city = input("Enter your city: ")

height_ft = height_cm / 30.48

print()
print("=" * 32)
print("       YOUR DETAILS")
print("=" * 32)
print(f"Name:   {full_name}")
print(f"Age:    {age} years")
print(f"Height: {height_cm} cm ({height_ft:.2f} ft)")
print(f"City:   {city}")
print("=" * 32)
print()


# -----------------------------------------------------------------------------
# Exercise 9: Simple Interest Calculator
# -----------------------------------------------------------------------------
principal = float(input("Enter principal amount: $"))
rate = float(input("Enter annual interest rate (%): "))
time = int(input("Enter time period (years): "))

simple_interest = (principal * rate * time) / 100
total_amount = principal + simple_interest

print(f"\n--- Simple Interest Report ---")
print(f"Principal:    ${principal:,.2f}")
print(f"Rate:         {rate}%")
print(f"Time:         {time} years")
print(f"Interest:     ${simple_interest:,.2f}")
print(f"Total Amount: ${total_amount:,.2f}")
print()


# -----------------------------------------------------------------------------
# Exercise 10: Mad Libs Game
# -----------------------------------------------------------------------------
print("=== MAD LIBS GAME ===")
noun = input("Enter a noun: ")
adjective = input("Enter an adjective: ")
verb = input("Enter a verb (past tense): ")
animal = input("Enter an animal: ")
food = input("Enter a food: ")
number = input("Enter a number: ")

print(f"\n--- YOUR STORY ---")
print(f"Once upon a time, a {adjective} {animal} found a {noun}.")
print(f"It {verb} around it {number} times and then ate some {food}.")
print(f"The end!")
