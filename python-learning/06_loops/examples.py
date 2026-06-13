"""
Phase 6: Loops - Code Examples
===============================
This file demonstrates all loop concepts with clear,
well-commented examples. Run this file to see the output.
"""

# ============================================================
# EXAMPLE 1: Basic for Loop
# ============================================================
print("=" * 50)
print("EXAMPLE 1: Basic for Loop")
print("=" * 50)

# Iterating over a list
fruits = ["apple", "banana", "cherry", "mango"]
print("My favorite fruits:")
for fruit in fruits:
    print(f"  - {fruit}")

print()

# Iterating over a string (each character)
word = "Python"
print(f"Letters in '{word}':")
for letter in word:
    print(f"  {letter}", end=" ")  # end=" " prints on the same line
print()  # New line after the loop

print()


# ============================================================
# EXAMPLE 2: The range() Function
# ============================================================
print("=" * 50)
print("EXAMPLE 2: The range() Function")
print("=" * 50)

# range(stop) — 0 to stop-1
print("range(5):", end=" ")
for i in range(5):
    print(i, end=" ")  # 0 1 2 3 4
print()

# range(start, stop) — start to stop-1
print("range(3, 8):", end=" ")
for i in range(3, 8):
    print(i, end=" ")  # 3 4 5 6 7
print()

# range(start, stop, step) — with custom step
print("range(0, 20, 3):", end=" ")
for i in range(0, 20, 3):
    print(i, end=" ")  # 0 3 6 9 12 15 18
print()

# Counting backwards
print("range(10, 0, -1):", end=" ")
for i in range(10, 0, -1):
    print(i, end=" ")  # 10 9 8 7 6 5 4 3 2 1
print()

# Even numbers from 2 to 20
print("Even numbers 2-20:", end=" ")
for i in range(2, 21, 2):
    print(i, end=" ")  # 2 4 6 8 10 12 14 16 18 20
print()

print()


# ============================================================
# EXAMPLE 3: Basic while Loop
# ============================================================
print("=" * 50)
print("EXAMPLE 3: Basic while Loop")
print("=" * 50)

# Counting with while
count = 1
print("Counting to 5:")
while count <= 5:
    print(f"  Count: {count}")
    count += 1  # Don't forget this! Without it, infinite loop.

print(f"Loop ended. Final count: {count}")

print()

# Halving a number until it's less than 1
number = 100
print(f"Halving {number}:")
while number >= 1:
    print(f"  {number}", end=" → ")
    number /= 2  # Divide by 2
print("done!")

print()


# ============================================================
# EXAMPLE 4: while Loop for Input Validation
# ============================================================
print("=" * 50)
print("EXAMPLE 4: Input Validation (Simulated)")
print("=" * 50)

# Simulating user input validation
# In real code, you'd use input(). Here we simulate with a list.
simulated_inputs = ["abc", "-5", "0", "25"]
input_index = 0

print("Simulating: 'Enter a positive number'")
while input_index < len(simulated_inputs):
    user_input = simulated_inputs[input_index]
    input_index += 1

    # Try to convert to a number
    try:
        number = int(user_input)
        if number > 0:
            print(f"  '{user_input}' → Valid! Got: {number}")
            break  # Exit the loop — we got valid input
        else:
            print(f"  '{user_input}' → Not positive. Try again.")
    except ValueError:
        print(f"  '{user_input}' → Not a number. Try again.")

print()


# ============================================================
# EXAMPLE 5: break and continue
# ============================================================
print("=" * 50)
print("EXAMPLE 5: break and continue")
print("=" * 50)

# BREAK — stop the loop when we find what we want
print("Searching for 'mango' in list:")
fruits = ["apple", "banana", "mango", "cherry", "grape"]
for fruit in fruits:
    if fruit == "mango":
        print(f"  Found '{fruit}'! Stopping search.")
        break
    print(f"  Checking '{fruit}'... not it.")

print()

# CONTINUE — skip certain items
print("Printing only odd numbers from 1-10:")
for i in range(1, 11):
    if i % 2 == 0:  # If even, skip it
        continue
    print(f"  {i}", end=" ")
print()

print()

# Another continue example — skip negative numbers
print("Processing only positive numbers:")
numbers = [5, -3, 8, -1, 0, 12, -7, 3]
total = 0
for num in numbers:
    if num <= 0:
        print(f"  Skipping {num}")
        continue
    total += num
    print(f"  Adding {num}, running total: {total}")
print(f"Sum of positives: {total}")

print()


# ============================================================
# EXAMPLE 6: Loop with else Clause
# ============================================================
print("=" * 50)
print("EXAMPLE 6: Loop with else")
print("=" * 50)

# The else block runs only if the loop completed WITHOUT break
print("Searching for 99 in [1, 2, 3, 4, 5]:")
for num in [1, 2, 3, 4, 5]:
    if num == 99:
        print("  Found 99!")
        break
else:
    print("  99 not found in the list.")  # This runs because no break

print()

print("Searching for 3 in [1, 2, 3, 4, 5]:")
for num in [1, 2, 3, 4, 5]:
    if num == 3:
        print("  Found 3!")
        break
else:
    print("  3 not found.")  # This does NOT run because break was triggered

print()


# ============================================================
# EXAMPLE 7: Nested Loops
# ============================================================
print("=" * 50)
print("EXAMPLE 7: Nested Loops")
print("=" * 50)

# Multiplication table (partial)
print("Multiplication table (1-5) x (1-5):")
print()
# Header row
print("    ", end="")
for j in range(1, 6):
    print(f"{j:4}", end="")
print()
print("    " + "----" * 5)

# Table body
for i in range(1, 6):          # Outer loop: rows
    print(f"{i:2} |", end="")
    for j in range(1, 6):      # Inner loop: columns
        print(f"{i * j:4}", end="")
    print()  # New line after each row

print()


# ============================================================
# EXAMPLE 8: Loop Patterns
# ============================================================
print("=" * 50)
print("EXAMPLE 8: Common Loop Patterns")
print("=" * 50)

# Pattern 1: COUNTING
print("Pattern 1 — Counting vowels:")
text = "Hello World, Welcome to Python!"
vowel_count = 0
for char in text.lower():
    if char in "aeiou":
        vowel_count += 1
print(f"  '{text}' has {vowel_count} vowels.")
print()

# Pattern 2: ACCUMULATION (Building up a result)
print("Pattern 2 — Factorial of 6:")
n = 6
factorial = 1
for i in range(1, n + 1):
    factorial *= i  # Multiply running product by current number
    print(f"  {i}! = {factorial}")
print()

# Pattern 3: SEARCHING
print("Pattern 3 — Finding first even number:")
numbers = [7, 3, 9, 4, 11, 6]
for num in numbers:
    if num % 2 == 0:
        print(f"  First even number: {num}")
        break
print()

# Pattern 4: FILTERING
print("Pattern 4 — Filtering passing scores:")
all_scores = [45, 78, 92, 33, 67, 88, 51, 29, 75]
passing = []
for score in all_scores:
    if score >= 50:
        passing.append(score)
print(f"  All scores: {all_scores}")
print(f"  Passing (>=50): {passing}")

print()


# ============================================================
# EXAMPLE 9: Star/Character Patterns
# ============================================================
print("=" * 50)
print("EXAMPLE 9: Star Patterns")
print("=" * 50)

# Right-angled triangle
print("Right triangle (height 5):")
for i in range(1, 6):
    print("  " + "* " * i)

print()

# Inverted triangle
print("Inverted triangle (height 5):")
for i in range(5, 0, -1):
    print("  " + "* " * i)

print()

# Pyramid (centered)
print("Pyramid (height 5):")
height = 5
for i in range(1, height + 1):
    spaces = " " * (height - i)
    stars = "* " * i
    print(f"  {spaces}{stars}")

print()


# ============================================================
# EXAMPLE 10: enumerate() and zip()
# ============================================================
print("=" * 50)
print("EXAMPLE 10: enumerate() and zip()")
print("=" * 50)

# enumerate — get both index and value
print("Using enumerate():")
students = ["Alice", "Bob", "Charlie", "Diana"]
for index, name in enumerate(students, start=1):  # start=1 to count from 1
    print(f"  Student #{index}: {name}")

print()

# zip — iterate over multiple lists together
print("Using zip():")
subjects = ["Math", "Science", "English"]
scores = [95, 88, 76]
grades = ["A", "B", "C"]

for subject, score, grade in zip(subjects, scores, grades):
    print(f"  {subject}: {score} ({grade})")

print()


# ============================================================
# EXAMPLE 11: Practical — Fibonacci Sequence
# ============================================================
print("=" * 50)
print("EXAMPLE 11: Fibonacci Sequence")
print("=" * 50)

# Fibonacci: each number is the sum of the two before it
# 0, 1, 1, 2, 3, 5, 8, 13, 21, ...

n_terms = 15
a, b = 0, 1  # Start with the first two Fibonacci numbers

print(f"First {n_terms} Fibonacci numbers:")
print("  ", end="")
for _ in range(n_terms):  # _ means we don't need the loop variable
    print(a, end=" ")
    a, b = b, a + b  # Simultaneously update both variables

print()
print()

print("=" * 50)
print("End of Examples! Now try the exercises.")
print("=" * 50)
