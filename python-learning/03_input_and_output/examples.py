# =============================================================================
# Phase 3: Input and Output — Examples
# =============================================================================
# This file demonstrates:
#   - Getting user input with input()
#   - Type conversion with int(), float(), str()
#   - Advanced print() usage (sep, end)
#   - String formatting with f-strings
# =============================================================================
#
# NOTE: This file contains input() calls, so it's INTERACTIVE.
# Run it and type your answers when prompted!
# Command: python3 examples.py
# =============================================================================


# -----------------------------------------------------------------------------
# Example 1: Basic Input
# -----------------------------------------------------------------------------
# input() pauses the program and waits for the user to type something.
# Whatever the user types is stored as a STRING.

print("--- Example 1: Basic Input ---")
name = input("What is your name? ")
print("Hello,", name, "! Welcome to Python!")
print()


# -----------------------------------------------------------------------------
# Example 2: Input is Always a String
# -----------------------------------------------------------------------------
# Even if the user types a number, input() returns it as a string.

print("--- Example 2: Input is Always a String ---")
favorite_number = input("What is your favorite number? ")
print("You entered:", favorite_number)
print("Type of your input:", type(favorite_number))    # <class 'str'>
print()


# -----------------------------------------------------------------------------
# Example 3: Type Conversion — String to Integer
# -----------------------------------------------------------------------------
# To do math with user input, we need to convert it to a number.

print("--- Example 3: Converting Input to Integer ---")
age = int(input("Enter your age: "))              # Convert string to int
future_age = age + 10
print("Your age:", age)
print("Your age in 10 years:", future_age)
print("Type:", type(age))                          # <class 'int'>
print()


# -----------------------------------------------------------------------------
# Example 4: Type Conversion — String to Float
# -----------------------------------------------------------------------------
# Use float() when you need decimal numbers.

print("--- Example 4: Converting Input to Float ---")
weight = float(input("Enter your weight in kg: "))
weight_in_pounds = weight * 2.205
print("Your weight:", weight, "kg")
print("In pounds:", weight_in_pounds, "lbs")
print()


# -----------------------------------------------------------------------------
# Example 5: Simple Calculator
# -----------------------------------------------------------------------------
# A classic beginner program — adding two numbers.

print("--- Example 5: Simple Calculator ---")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

total = num1 + num2
difference = num1 - num2
product = num1 * num2
quotient = num1 / num2

print("Sum:", total)
print("Difference:", difference)
print("Product:", product)
print("Quotient:", quotient)
print()


# -----------------------------------------------------------------------------
# Example 6: f-strings — The Modern Way to Format Strings
# -----------------------------------------------------------------------------
# f-strings let you embed variables directly inside strings.
# Just put 'f' before the quote and use {variable_name}.

print("--- Example 6: f-strings ---")
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
birth_year = int(input("Enter your birth year: "))

current_year = 2026
approx_age = current_year - birth_year

# Using f-strings to create formatted output:
print(f"Full name: {first_name} {last_name}")
print(f"Birth year: {birth_year}")
print(f"Approximate age in {current_year}: {approx_age}")
print()


# -----------------------------------------------------------------------------
# Example 7: f-string — Math Inside Curly Braces
# -----------------------------------------------------------------------------
# You can do calculations right inside the curly braces!

print("--- Example 7: Math in f-strings ---")
length = float(input("Enter rectangle length: "))
width = float(input("Enter rectangle width: "))

print(f"Area: {length * width}")
print(f"Perimeter: {2 * (length + width)}")
print()


# -----------------------------------------------------------------------------
# Example 8: f-string — Formatting Numbers
# -----------------------------------------------------------------------------
# Control how numbers look using format specifiers.

print("--- Example 8: Formatting Numbers ---")
price = 49.99
quantity = int(input("How many items? "))
total = price * quantity

# :.2f means "show 2 decimal places"
print(f"Price per item: ${price:.2f}")
print(f"Quantity: {quantity}")
print(f"Total: ${total:.2f}")

# :, adds comma separators for large numbers
big_number = 1500000
print(f"Big number: {big_number:,}")        # 1,500,000

# Percentage formatting
score = 17
out_of = 20
percentage = score / out_of
print(f"Score: {score}/{out_of} = {percentage:.1%}")    # 85.0%
print()


# -----------------------------------------------------------------------------
# Example 9: print() — sep and end Parameters
# -----------------------------------------------------------------------------
# sep controls what goes BETWEEN items (default: space)
# end controls what goes AFTER all items (default: newline)

print("--- Example 9: sep and end ---")

# Custom separator
print("2026", "06", "13", sep="-")          # 2026-06-13
print("Alice", "Bob", "Charlie", sep=" | ")  # Alice | Bob | Charlie

# Custom ending
print("Loading", end="")
print(".", end="")
print(".", end="")
print(".", end="")
print(" Done!")                              # Loading.... Done!

# Combining sep and end
print("A", "B", "C", sep="-", end="!\n")    # A-B-C!
print()


# -----------------------------------------------------------------------------
# Example 10: String Concatenation vs f-strings
# -----------------------------------------------------------------------------
# Let's compare different ways to build strings.

print("--- Example 10: Concatenation vs f-strings ---")
city = input("Enter your city: ")
country = input("Enter your country: ")

# Method 1: Concatenation (hard to read with many variables)
print("I live in " + city + ", " + country + ".")

# Method 2: print() with commas (adds spaces automatically)
print("I live in", city + ",", country + ".")

# Method 3: f-string (cleanest and most readable!) ✅
print(f"I live in {city}, {country}.")
print()


# -----------------------------------------------------------------------------
# Example 11: Multi-line f-strings
# -----------------------------------------------------------------------------
# You can use triple-quoted f-strings for multi-line formatted text.

print("--- Example 11: Multi-line f-strings ---")
item = input("What did you buy? ")
cost = float(input("How much did it cost? "))
tax_rate = 0.18
tax = cost * tax_rate
final = cost + tax

receipt = f"""
╔══════════════════════════════╗
         PURCHASE RECEIPT       
╚══════════════════════════════╝
  Item:     {item}
  Price:    ${cost:.2f}
  Tax (18%):${tax:.2f}
  ─────────────────────
  Total:    ${final:.2f}
"""
print(receipt)


# -----------------------------------------------------------------------------
# Example 12: Temperature Converter
# -----------------------------------------------------------------------------
# A practical interactive program.

print("--- Example 12: Temperature Converter ---")
celsius = float(input("Enter temperature in Celsius: "))

fahrenheit = (celsius * 9/5) + 32

print(f"{celsius}°C = {fahrenheit:.1f}°F")

# Some reference points:
print(f"\nReference: 0°C = {(0 * 9/5) + 32:.0f}°F (freezing point)")
print(f"Reference: 100°C = {(100 * 9/5) + 32:.0f}°F (boiling point)")


# =============================================================================
# 🎉 Great job running through these interactive examples!
# Try changing the inputs to see different outputs.
# =============================================================================
