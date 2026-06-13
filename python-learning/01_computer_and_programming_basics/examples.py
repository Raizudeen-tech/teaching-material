# =============================================================================
# Phase 1: Computer & Programming Basics — Examples
# =============================================================================
# This file demonstrates the basics of Python programming:
#   - How to write and run a Python script
#   - How to use the print() function
#   - How to write comments
#   - Basic script structure
# =============================================================================


# -----------------------------------------------------------------------------
# Example 1: Your Very First Program — Hello, World!
# -----------------------------------------------------------------------------
# The print() function displays text on the screen.
# Whatever you put inside the parentheses will be shown as output.

print("Hello, World!")


# -----------------------------------------------------------------------------
# Example 2: Printing Multiple Lines
# -----------------------------------------------------------------------------
# Each print() statement outputs on a new line.

print("Welcome to Python!")
print("This is my first program.")
print("I'm excited to learn coding!")


# -----------------------------------------------------------------------------
# Example 3: Printing Numbers
# -----------------------------------------------------------------------------
# You can print numbers without quotes.
# Numbers without quotes are treated as actual numbers (not text).

print(42)
print(3.14)
print(100)


# -----------------------------------------------------------------------------
# Example 4: Printing with Quotes — Single vs Double
# -----------------------------------------------------------------------------
# You can use either single quotes ('...') or double quotes ("...") for text.
# Both work exactly the same way. Choose one and be consistent!

print("Hello with double quotes!")
print('Hello with single quotes!')

# Useful when your text contains quotes:
print("It's a beautiful day!")      # Double quotes let you use apostrophes
print('She said "hello" to me.')    # Single quotes let you use double quotes inside


# -----------------------------------------------------------------------------
# Example 5: Printing Blank Lines
# -----------------------------------------------------------------------------
# Calling print() with nothing inside creates a blank line.
# Useful for making output easier to read.

print("Line 1")
print()                 # This prints a blank line
print("Line 3")


# -----------------------------------------------------------------------------
# Example 6: Printing Multiple Items
# -----------------------------------------------------------------------------
# You can print multiple things in one print() by separating them with commas.
# Python automatically adds a space between each item.

print("My name is", "Alice")
print("I am", 25, "years old")
print("The sum of 2 + 3 is", 2 + 3)


# -----------------------------------------------------------------------------
# Example 7: Basic Math with print()
# -----------------------------------------------------------------------------
# Python can do math! You can put calculations inside print().

print("Addition:", 5 + 3)          # Output: Addition: 8
print("Subtraction:", 10 - 4)      # Output: Subtraction: 6
print("Multiplication:", 6 * 7)    # Output: Multiplication: 42
print("Division:", 15 / 2)         # Output: Division: 7.5


# -----------------------------------------------------------------------------
# Example 8: Comments — Leaving Notes in Your Code
# -----------------------------------------------------------------------------
# This is a single-line comment. Python completely ignores this line.
# Comments start with the # symbol.

print("This line runs!")    # This comment is after code — also ignored by Python

# You can use comments to explain what your code does:
# The next line displays a greeting message
print("Good morning!")

# You can also "comment out" code to temporarily disable it:
# print("This line will NOT run because it's commented out")


# -----------------------------------------------------------------------------
# Example 9: Multi-line Strings (used as comments too)
# -----------------------------------------------------------------------------
# Triple quotes let you write text that spans multiple lines.

print("""
This is a
multi-line
string!
""")

# Triple quotes are also used as multi-line comments (docstrings):
"""
This is a multi-line comment.
Python technically sees it as a string,
but since we don't do anything with it, it's effectively a comment.
"""


# -----------------------------------------------------------------------------
# Example 10: A Simple Script — Personal Introduction
# -----------------------------------------------------------------------------
# A real program usually does something meaningful.
# Here's a simple script that introduces someone:

print("=" * 40)            # Prints '=' forty times to make a decorative line
print("  PERSONAL INTRODUCTION")
print("=" * 40)
print("Name:    Alice Johnson")
print("Age:     25")
print("City:    New York")
print("Country: USA")
print("Hobby:   Reading and Coding")
print("=" * 40)


# -----------------------------------------------------------------------------
# Example 11: Escape Characters
# -----------------------------------------------------------------------------
# Sometimes you need special characters in your text.
# Use backslash (\) followed by a special letter:

print("First line\nSecond line")    # \n = new line
print("Name:\tAlice")               # \t = tab (adds spacing)
print("She said \"hello\"")         # \" = double quote inside double quotes
print("Path: C:\\Users\\Alice")     # \\ = a single backslash


# -----------------------------------------------------------------------------
# Example 12: The Structure of a Python Script
# -----------------------------------------------------------------------------
# A well-organized Python script typically follows this structure:
#
# 1. Comments at the top explaining what the script does
# 2. The actual code
# 3. Comments throughout explaining complex parts
#
# Python reads and executes code FROM TOP TO BOTTOM.
# This means the order of your code matters!

# This runs first
print("Step 1: Starting the program")

# This runs second
print("Step 2: Doing some work")

# This runs third
print("Step 3: Program finished!")


# =============================================================================
# 🎉 Congratulations! You've seen the basics of Python!
# Try modifying these examples and running them to see what happens.
# Experimentation is the best way to learn!
# =============================================================================
