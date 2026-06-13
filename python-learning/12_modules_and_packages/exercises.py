"""
Phase 12: Modules & Packages — Exercises
==========================================
Practice using Python's built-in modules.
Complete each exercise by writing your code where indicated.

Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Hard
"""


# =============================================================================
# EXERCISE 1: Dice Simulator ⭐
# =============================================================================
# Create a dice simulator using the random module.
#
# a) roll_dice(num_dice=1, sides=6):
#    - Rolls `num_dice` dice, each with `sides` sides
#    - Returns a list of results
#    - Example: roll_dice(3, 6) → [4, 2, 6]
#
# b) dice_stats(rolls):
#    - Takes a list of dice rolls
#    - Returns a dictionary with: total, minimum, maximum, average
#    - Example: dice_stats([4, 2, 6]) → {"total": 12, "min": 2, "max": 6, "average": 4.0}
#
# c) simulate_rolls(num_simulations=1000, num_dice=2, sides=6):
#    - Rolls `num_dice` dice `num_simulations` times
#    - Returns a dictionary of {total: frequency}
#    - Example with 2 dice: {2: 30, 3: 55, 4: 82, ..., 12: 28}
#
# Test:
#   print(roll_dice(3))                  # e.g., [4, 2, 6]
#   print(dice_stats([4, 2, 6]))         # {"total": 12, "min": 2, "max": 6, "average": 4.0}
#   freq = simulate_rolls(10000, 2, 6)   # Frequency of sums with 2 dice
#   # 7 should appear most frequently!
#
# Hint: Use random.randint(1, sides) for each die roll
# Hint: Use a dictionary to count frequencies

import random

def roll_dice(num_dice=1, sides=6):
    pass  # Your code here

def dice_stats(rolls):
    pass  # Your code here

def simulate_rolls(num_simulations=1000, num_dice=2, sides=6):
    pass  # Your code here


# Uncomment to test:
# print("Single die:", roll_dice())
# print("3 dice:", roll_dice(3))
# print("2d20:", roll_dice(2, 20))
#
# rolls = roll_dice(5)
# print(f"\nRolled: {rolls}")
# print(f"Stats: {dice_stats(rolls)}")
#
# print("\nSimulating 10,000 rolls of 2d6:")
# freq = simulate_rolls(10000, 2, 6)
# for total in sorted(freq.keys()):
#     bar = "█" * (freq[total] // 50)
#     print(f"  {total:>2}: {freq[total]:>5} {bar}")


# =============================================================================
# EXERCISE 2: Random Password Generator ⭐⭐
# =============================================================================
# Create a password generator using random and string modules.
#
# a) generate_password(length=12, use_upper=True, use_lower=True,
#                       use_digits=True, use_special=True):
#    - Generates a random password with the specified character types
#    - Must include at least one character of each enabled type
#    - Returns the password string
#    - Raise ValueError if length < 4 (need room for at least one of each type)
#
# b) generate_multiple_passwords(count=5, **kwargs):
#    - Generates `count` passwords using generate_password
#    - Passes any additional keyword arguments to generate_password
#    - Returns a list of passwords
#
# c) check_password_has_variety(password):
#    - Returns a dictionary showing what character types are present:
#      {"uppercase": True, "lowercase": True, "digits": True, "special": False}
#
# Test:
#   print(generate_password())                          # Random 12-char password
#   print(generate_password(16, use_special=False))     # 16 chars, no special
#   passwords = generate_multiple_passwords(5, length=10)
#   for pwd in passwords:
#       print(pwd, check_password_has_variety(pwd))
#
# Hint: Use string.ascii_uppercase, string.ascii_lowercase, string.digits, string.punctuation
# Hint: Ensure at least one of each required type, then fill the rest randomly
# Hint: Shuffle the final password to mix up the guaranteed characters

import string

def generate_password(length=12, use_upper=True, use_lower=True,
                      use_digits=True, use_special=True):
    pass  # Your code here

def generate_multiple_passwords(count=5, **kwargs):
    pass  # Your code here

def check_password_has_variety(password):
    pass  # Your code here


# Uncomment to test:
# print("Generated passwords:")
# for _ in range(5):
#     pwd = generate_password()
#     variety = check_password_has_variety(pwd)
#     print(f"  {pwd}  →  {variety}")
#
# print("\nPasswords without special characters:")
# for pwd in generate_multiple_passwords(3, length=10, use_special=False):
#     print(f"  {pwd}")


# =============================================================================
# EXERCISE 3: Birthday Calculator ⭐⭐
# =============================================================================
# Create a birthday calculator using the datetime module.
#
# a) calculate_age(birth_date_str, date_format="%d/%m/%Y"):
#    - Takes a birth date string and its format
#    - Returns a dictionary with:
#      * "years": age in years
#      * "months": total months lived
#      * "days": total days lived
#      * "next_birthday": date of next birthday
#      * "days_until_birthday": days until next birthday
#
# b) get_day_of_week(date_str, date_format="%d/%m/%Y"):
#    - Returns the day of the week for a given date
#    - Example: get_day_of_week("15/08/1947") → "Friday"
#
# c) days_between(date1_str, date2_str, date_format="%d/%m/%Y"):
#    - Returns the number of days between two dates
#    - Always returns a positive number
#
# Test:
#   info = calculate_age("15/05/2000")
#   print(info)
#   print(get_day_of_week("01/01/2000"))     # "Saturday"
#   print(days_between("01/01/2024", "31/12/2024"))  # 365
#
# Hint: Use datetime.strptime() to parse date strings
# Hint: Use date.today() for current date
# Hint: For next birthday, check if this year's birthday has passed

from datetime import date, datetime, timedelta

def calculate_age(birth_date_str, date_format="%d/%m/%Y"):
    pass  # Your code here

def get_day_of_week(date_str, date_format="%d/%m/%Y"):
    pass  # Your code here

def days_between(date1_str, date2_str, date_format="%d/%m/%Y"):
    pass  # Your code here


# Uncomment to test:
# info = calculate_age("15/05/2000")
# print("Age info:", info)
#
# print(f"\n01/01/2000 was a: {get_day_of_week('01/01/2000')}")
# print(f"15/08/1947 was a: {get_day_of_week('15/08/1947')}")
#
# print(f"\nDays between 01/01/2024 and 31/12/2024: {days_between('01/01/2024', '31/12/2024')}")


# =============================================================================
# EXERCISE 4: File Explorer ⭐⭐
# =============================================================================
# Create a file explorer using the os module.
#
# a) explore_directory(path="."):
#    - Lists all items in the directory
#    - For each item, show: type (📁/📄), name, size (for files)
#    - Returns a dictionary with:
#      * "files": list of file names
#      * "directories": list of directory names
#      * "total_files": count of files
#      * "total_dirs": count of directories
#      * "total_size": total size of all files in bytes
#
# b) find_files_by_extension(path=".", extension=".py"):
#    - Finds all files with the given extension in the directory
#    - Returns a list of matching file names
#
# c) get_file_info(filepath):
#    - Returns a dictionary with file information:
#      * "name": file name
#      * "extension": file extension
#      * "size_bytes": file size in bytes
#      * "size_readable": human-readable size (e.g., "1.5 KB", "2.3 MB")
#      * "exists": whether the file exists
#
# Test:
#   info = explore_directory(".")
#   py_files = find_files_by_extension(".", ".py")
#   file_info = get_file_info("exercises.py")
#
# Hint: Use os.listdir(), os.path.isfile(), os.path.isdir()
# Hint: Use os.path.getsize() for file sizes
# Hint: 1 KB = 1024 bytes, 1 MB = 1024 KB

import os

def explore_directory(path="."):
    pass  # Your code here

def find_files_by_extension(path=".", extension=".py"):
    pass  # Your code here

def get_file_info(filepath):
    pass  # Your code here


# Uncomment to test:
# info = explore_directory(".")
# print(f"Files: {info['total_files']}, Directories: {info['total_dirs']}")
# print(f"Total size: {info['total_size']} bytes")
#
# py_files = find_files_by_extension(".", ".py")
# print(f"\nPython files: {py_files}")
#
# for f in py_files[:3]:
#     print(f"\n{get_file_info(f)}")


# =============================================================================
# EXERCISE 5: Math Quiz Generator ⭐⭐⭐
# =============================================================================
# Create an interactive math quiz using math and random modules.
#
# a) generate_question(difficulty="easy"):
#    - Generates a random math question based on difficulty:
#      * easy: addition/subtraction with numbers 1-20
#      * medium: multiplication/division with numbers 1-12
#      * hard: square roots, powers, or factorials
#    - Returns a tuple: (question_string, correct_answer)
#    - For division, ensure it divides evenly (no decimals)
#    - For square roots, use perfect squares only
#
# b) run_quiz(num_questions=5, difficulty="easy"):
#    - Runs an interactive quiz (use input() for answers)
#    - Tracks score and displays results at the end
#    - Shows time taken for the whole quiz
#    - Returns a dictionary with:
#      * "score": number correct
#      * "total": total questions
#      * "percentage": percentage correct
#      * "time_seconds": total time taken
#
# c) generate_quiz_report(results):
#    - Takes the results dict and prints a formatted report
#    - Include grade: 90%+ = A, 80%+ = B, 70%+ = C, etc.
#
# Test:
#   q, a = generate_question("easy")
#   print(f"Question: {q}, Answer: {a}")
#   # run_quiz(5, "medium")  # Interactive
#
# Hint: For clean division, generate answer first, then create the problem
#   answer = random.randint(1, 12)
#   b = random.randint(1, 12)
#   a = answer * b  # Now a / b = answer (no decimals!)
# Hint: For square roots, use perfect squares: [1,4,9,16,25,36,49,64,81,100,121,144]
# Hint: Use time.time() to measure elapsed time

import math
import time

def generate_question(difficulty="easy"):
    pass  # Your code here

def run_quiz(num_questions=5, difficulty="easy"):
    pass  # Your code here

def generate_quiz_report(results):
    pass  # Your code here


# Uncomment to test (non-interactive):
# for diff in ["easy", "medium", "hard"]:
#     print(f"\n{diff.upper()} questions:")
#     for _ in range(3):
#         q, a = generate_question(diff)
#         print(f"  Q: {q}  A: {a}")

# Uncomment for interactive quiz:
# results = run_quiz(5, "easy")
# generate_quiz_report(results)


# =============================================================================
# BONUS: Create Your Own Utility Module ⭐⭐⭐
# =============================================================================
# Create a file called `my_utils.py` with the following utility functions:
#
# a) format_number(n):
#    - Formats a number with commas: 1000000 → "1,000,000"
#
# b) format_filesize(size_bytes):
#    - Converts bytes to human-readable: 1536 → "1.50 KB"
#
# c) format_duration(seconds):
#    - Converts seconds to readable duration: 3661 → "1h 1m 1s"
#
# d) random_color():
#    - Returns a random hex color: "#A3F2C1"
#
# e) slugify(text):
#    - Converts text to URL-friendly slug: "Hello World!" → "hello-world"
#
# Then import and test your module in this file.
#
# Hint: Create the file using open() and write(), then import it
# Hint: Don't forget if __name__ == "__main__": for your module

# Your code here
