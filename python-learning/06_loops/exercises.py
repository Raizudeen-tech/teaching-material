"""
Phase 6: Loops - Exercises
===========================
Complete each exercise by replacing the 'pass' statements
and '...' placeholders with your own code.

Test your solutions by running this file:
    python exercises.py

Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Challenging
"""


# ============================================================
# EXERCISE 1: Multiplication Table ⭐
# ============================================================
# Ask the user for a number and print its multiplication table
# from 1 to 10.
#
# Expected behavior:
#   Input:  Enter a number: 7
#   Output:
#     7 x 1 = 7
#     7 x 2 = 14
#     7 x 3 = 21
#     ...
#     7 x 10 = 70
#
# Hint: Use a for loop with range(1, 11).

def multiplication_table():
    print("--- Multiplication Table ---")
    # Step 1: Get a number from the user
    # Step 2: Use a for loop to print the table (1 to 10)
    pass


# ============================================================
# EXERCISE 2: Sum of First N Numbers ⭐
# ============================================================
# Ask the user for a number N and calculate the sum of all
# numbers from 1 to N.
#
# Expected behavior:
#   Input:  Enter N: 5
#   Output: Sum of 1 to 5 = 15
#           (because 1 + 2 + 3 + 4 + 5 = 15)
#
# Hint: Use a variable 'total = 0' and add each number in the loop.
#       Alternatively, use the formula: N * (N + 1) // 2 to verify.

def sum_of_n():
    print("--- Sum of First N Numbers ---")
    # Step 1: Get N from the user
    # Step 2: Use a loop to sum numbers from 1 to N
    # Step 3: Print the result
    pass


# ============================================================
# EXERCISE 3: Number Guessing Game ⭐⭐
# ============================================================
# Generate a random number between 1 and 50. Let the user
# keep guessing until they get it right.
#
# After each guess, tell them if their guess is too high,
# too low, or correct. Also count the number of attempts.
#
# Expected behavior:
#   The computer picked a number between 1 and 50.
#   Enter your guess: 25
#   Too high! Try again.
#   Enter your guess: 12
#   Too low! Try again.
#   Enter your guess: 18
#   Correct! You got it in 3 attempts!
#
# Hint: Use 'import random' and 'random.randint(1, 50)'.
#       Use a while loop that runs until the guess is correct.

import random

def number_guessing_game():
    print("--- Number Guessing Game ---")
    # Step 1: Generate a random number between 1 and 50
    # secret = random.randint(1, 50)
    # Step 2: Set up a counter for attempts
    # Step 3: Use a while loop to keep asking for guesses
    # Step 4: Compare guess with secret — print "Too high", "Too low", or "Correct"
    # Step 5: When correct, print the number of attempts
    pass


# ============================================================
# EXERCISE 4: Print Triangle Pattern ⭐⭐
# ============================================================
# Ask the user for a height and print a right-angled triangle
# made of stars.
#
# Expected behavior:
#   Input:  Enter height: 5
#   Output:
#     *
#     * *
#     * * *
#     * * * *
#     * * * * *
#
# Bonus: Also print an inverted triangle:
#     * * * * *
#     * * * *
#     * * *
#     * *
#     *
#
# Hint: The number of stars on each row equals the row number.
#       Use range(1, height + 1) for the outer loop.

def print_triangle():
    print("--- Triangle Pattern ---")
    # Step 1: Get height from user
    # Step 2: Use a for loop to print each row
    # Step 3: Each row has 'i' stars where i is the row number
    pass


# ============================================================
# EXERCISE 5: Pyramid Pattern ⭐⭐
# ============================================================
# Print a centered pyramid of given height.
#
# Expected behavior for height = 5:
#         *
#        * *
#       * * *
#      * * * *
#     * * * * *
#
# Hint: Each row has (height - row_number) leading spaces
#       and row_number stars separated by spaces.

def print_pyramid():
    print("--- Pyramid Pattern ---")
    # Step 1: Get height from user
    # Step 2: For each row, calculate spaces and stars
    # Step 3: Print spaces followed by stars
    pass


# ============================================================
# EXERCISE 6: Fibonacci Sequence ⭐⭐
# ============================================================
# Print the first N numbers of the Fibonacci sequence.
#
# Fibonacci: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...
# Each number is the sum of the two before it.
#
# Expected behavior:
#   Input:  How many terms? 10
#   Output: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34
#
# Hint: Start with a=0, b=1. In each iteration, print a,
#       then update: a, b = b, a + b

def fibonacci():
    print("--- Fibonacci Sequence ---")
    # Step 1: Get the number of terms from the user
    # Step 2: Initialize first two numbers: a = 0, b = 1
    # Step 3: Loop N times, printing each number
    # Step 4: Update a and b in each iteration
    pass


# ============================================================
# EXERCISE 7: Countdown Timer ⭐⭐
# ============================================================
# Create a countdown from N to 0, printing each number.
# At 0, print "Time's up!". Also print a message at 
# specific milestones.
#
# Expected behavior:
#   Input:  Enter countdown start: 10
#   Output:
#     10...
#     9...
#     8...
#     ...
#     3... Almost there!
#     2...
#     1...
#     Time's up! 🎉
#
# Bonus: Use time.sleep(1) to make it a real-time countdown.
#        (import time)
#
# Hint: Use a while loop or for loop with range(n, -1, -1).
#       The "Almost there!" message appears when count <= 3 and count > 0.

def countdown_timer():
    print("--- Countdown Timer ---")
    # Step 1: Get the starting number from user
    # Step 2: Loop from N down to 1
    # Step 3: Print each number, with special messages at milestones
    # Step 4: Print "Time's up!" at the end
    pass


# ============================================================
# EXERCISE 8: Prime Number Checker ⭐⭐⭐
# ============================================================
# Ask the user for a number and check if it's a prime number.
#
# A prime number is a number greater than 1 that has no
# divisors other than 1 and itself.
# Examples: 2, 3, 5, 7, 11, 13, 17, 19, 23, ...
#
# Expected behavior:
#   Input:  Enter a number: 17
#   Output: 17 is a prime number!
#
#   Input:  Enter a number: 15
#   Output: 15 is not a prime number (divisible by 3).
#
# Hint: Loop from 2 to the square root of the number.
#       If any number divides evenly (remainder 0), it's not prime.
#       You can use int(n ** 0.5) + 1 as the upper limit.

def prime_checker():
    print("--- Prime Number Checker ---")
    # Step 1: Get a number from the user
    # Step 2: Handle edge cases (numbers <= 1 are not prime)
    # Step 3: Loop from 2 to sqrt(n), checking for divisors
    # Step 4: If a divisor is found, it's not prime. Otherwise, it is.
    pass


# ============================================================
# EXERCISE 9: Sum of Digits ⭐⭐⭐
# ============================================================
# Ask the user for a number and find the sum of its digits.
#
# Expected behavior:
#   Input:  Enter a number: 12345
#   Output: Sum of digits of 12345 = 15
#           (because 1 + 2 + 3 + 4 + 5 = 15)
#
# Hint: Method 1 — Use a while loop with % 10 (gets last digit)
#       and // 10 (removes last digit).
#       Method 2 — Convert to string and loop through each character.

def sum_of_digits():
    print("--- Sum of Digits ---")
    # Step 1: Get a number from the user
    # Step 2: Calculate the sum of its digits using a loop
    # Step 3: Print the result
    pass


# ============================================================
# Run the exercises — uncomment the ones you want to test
# ============================================================
if __name__ == "__main__":
    # Uncomment one at a time to test your solutions:

    # multiplication_table()
    # sum_of_n()
    # number_guessing_game()
    # print_triangle()
    # print_pyramid()
    # fibonacci()
    # countdown_timer()
    # prime_checker()
    # sum_of_digits()

    print("\nUncomment the exercises in the main block to test them!")
