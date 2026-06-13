"""
Phase 6: Loops - Solutions
===========================
Full solutions to all exercises. Try to solve them yourself
before looking here!
"""
import random
import time


# ============================================================
# SOLUTION 1: Multiplication Table
# ============================================================

def multiplication_table():
    print("--- Multiplication Table ---")
    num = int(input("Enter a number: "))

    print(f"\nMultiplication table for {num}:")
    for i in range(1, 11):
        result = num * i
        print(f"  {num} x {i} = {result}")


# ============================================================
# SOLUTION 2: Sum of First N Numbers
# ============================================================

def sum_of_n():
    print("--- Sum of First N Numbers ---")
    n = int(input("Enter N: "))

    total = 0
    for i in range(1, n + 1):
        total += i

    print(f"Sum of 1 to {n} = {total}")

    # Verify with formula
    formula_result = n * (n + 1) // 2
    print(f"Verification (formula): {formula_result}")


# ============================================================
# SOLUTION 3: Number Guessing Game
# ============================================================

def number_guessing_game():
    print("--- Number Guessing Game ---")
    secret = random.randint(1, 50)
    attempts = 0

    print("I'm thinking of a number between 1 and 50.")

    while True:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < secret:
            print("Too low! Try again.")
        elif guess > secret:
            print("Too high! Try again.")
        else:
            print(f"🎉 Correct! You got it in {attempts} attempt(s)!")
            break


# ============================================================
# SOLUTION 4: Print Triangle Pattern
# ============================================================

def print_triangle():
    print("--- Triangle Pattern ---")
    height = int(input("Enter height: "))

    # Right-angled triangle
    print("\nRight-angled triangle:")
    for i in range(1, height + 1):
        print("* " * i)

    # Inverted triangle (bonus)
    print("\nInverted triangle:")
    for i in range(height, 0, -1):
        print("* " * i)


# ============================================================
# SOLUTION 5: Pyramid Pattern
# ============================================================

def print_pyramid():
    print("--- Pyramid Pattern ---")
    height = int(input("Enter height: "))

    print("\nPyramid:")
    for i in range(1, height + 1):
        # Leading spaces to center the pyramid
        spaces = " " * (height - i)
        # Stars separated by spaces
        stars = "* " * i
        print(spaces + stars)


# ============================================================
# SOLUTION 6: Fibonacci Sequence
# ============================================================

def fibonacci():
    print("--- Fibonacci Sequence ---")
    n = int(input("How many terms? "))

    if n <= 0:
        print("Please enter a positive number.")
        return

    a, b = 0, 1
    print(f"\nFirst {n} Fibonacci numbers:")

    fib_numbers = []
    for _ in range(n):
        fib_numbers.append(str(a))
        a, b = b, a + b

    print(", ".join(fib_numbers))


# ============================================================
# SOLUTION 7: Countdown Timer
# ============================================================

def countdown_timer():
    print("--- Countdown Timer ---")
    start = int(input("Enter countdown start: "))

    print("\nCountdown started!")
    for i in range(start, 0, -1):
        if i <= 3:
            print(f"  {i}... Almost there!")
        else:
            print(f"  {i}...")
        # Uncomment the next line for real-time countdown:
        # time.sleep(1)

    print("  🎉 Time's up!")


# ============================================================
# SOLUTION 8: Prime Number Checker
# ============================================================

def prime_checker():
    print("--- Prime Number Checker ---")
    num = int(input("Enter a number: "))

    if num <= 1:
        print(f"{num} is not a prime number.")
        return

    is_prime = True
    # Check divisibility from 2 to sqrt(num)
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            print(f"{num} is not a prime number (divisible by {i}).")
            is_prime = False
            break

    if is_prime:
        print(f"{num} is a prime number!")


# ============================================================
# SOLUTION 9: Sum of Digits
# ============================================================

def sum_of_digits():
    print("--- Sum of Digits ---")
    number = int(input("Enter a number: "))

    # Method 1: Using modulo and integer division
    temp = abs(number)  # Handle negative numbers
    digit_sum = 0
    while temp > 0:
        digit = temp % 10       # Get the last digit
        digit_sum += digit      # Add it to the sum
        temp = temp // 10       # Remove the last digit

    print(f"Sum of digits of {number} = {digit_sum}")

    # Method 2: Using string conversion (alternative)
    digit_sum_v2 = sum(int(d) for d in str(abs(number)))
    print(f"Verification (string method): {digit_sum_v2}")


# ============================================================
# Run the solutions — uncomment the ones you want to test
# ============================================================
if __name__ == "__main__":
    # Uncomment one at a time to test:

    # multiplication_table()
    # sum_of_n()
    # number_guessing_game()
    # print_triangle()
    # print_pyramid()
    # fibonacci()
    # countdown_timer()
    # prime_checker()
    # sum_of_digits()

    print("Uncomment the solutions in the main block to test them!")
