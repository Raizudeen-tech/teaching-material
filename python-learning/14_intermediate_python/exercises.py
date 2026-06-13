"""
Phase 14: Intermediate Python — Exercises
===========================================

Complete each exercise by filling in the code where indicated.
These exercises will help you internalize Pythonic patterns.

Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Challenging

Check solutions.py after giving each exercise a genuine attempt.
"""


# =============================================================================
# EXERCISE 1: List Comprehension Practice ⭐
# =============================================================================
"""
Rewrite each of the following loops as a single list comprehension.
Replace the `None` with your comprehension.
"""

# 1a. Create a list of cubes from 1 to 10
# Loop version:
cubes_loop = []
for x in range(1, 11):
    cubes_loop.append(x ** 3)
# Your comprehension:
cubes = None  # TODO

# 1b. Extract all vowels from a string
text = "The quick brown fox jumps over the lazy dog"
# Loop version:
vowels_loop = []
for char in text:
    if char.lower() in 'aeiou':
        vowels_loop.append(char)
# Your comprehension:
vowels = None  # TODO

# 1c. Get the first letter of each word, uppercased
words = ["hello", "world", "python", "programming"]
# Loop version:
initials_loop = []
for word in words:
    initials_loop.append(word[0].upper())
# Your comprehension:
initials = None  # TODO

# 1d. Flatten a list of lists
nested = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]
# Loop version:
flat_loop = []
for sublist in nested:
    for item in sublist:
        flat_loop.append(item)
# Your comprehension:
flat = None  # TODO

# 1e. Create a list of (number, square) tuples for even numbers 1-20
# Loop version:
pairs_loop = []
for x in range(1, 21):
    if x % 2 == 0:
        pairs_loop.append((x, x ** 2))
# Your comprehension:
pairs = None  # TODO

# Uncomment to verify:
# print("1a cubes:", cubes)
# print("1b vowels:", vowels)
# print("1c initials:", initials)
# print("1d flat:", flat)
# print("1e pairs:", pairs)


# =============================================================================
# EXERCISE 2: Dictionary Comprehension Practice ⭐
# =============================================================================
"""
Create dictionaries using comprehensions.
Replace the `None` with your comprehension.
"""

# 2a. Create a dict mapping words to their lengths
words = ["python", "java", "javascript", "go", "rust", "swift"]
word_lengths = None  # TODO: {'python': 6, 'java': 4, ...}

# 2b. Create a dict of {letter: ascii_code} for a-z
# Hint: ord('a') gives the ASCII code of 'a', chr(97) gives 'a'
ascii_map = None  # TODO: {'a': 97, 'b': 98, ...}

# 2c. Filter a dictionary — keep only items where value > 50
scores = {"Alice": 85, "Bob": 42, "Charlie": 91, "Diana": 37, "Eve": 68}
passing = None  # TODO: only students with score > 50

# 2d. Swap keys and values
colors = {"red": "#FF0000", "green": "#00FF00", "blue": "#0000FF"}
hex_to_name = None  # TODO: {'#FF0000': 'red', ...}

# Uncomment to verify:
# print("2a word_lengths:", word_lengths)
# print("2b ascii_map:", ascii_map)
# print("2c passing:", passing)
# print("2d hex_to_name:", hex_to_name)


# =============================================================================
# EXERCISE 3: Lambda, Map, and Filter ⭐⭐
# =============================================================================
"""
Use map(), filter(), and lambda to transform data.
Replace the `None` with your solution.
"""

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15, 20, 25]

# 3a. Use map to create a list where each number is tripled
tripled = None  # TODO: use map + lambda

# 3b. Use filter to keep only numbers divisible by 3
divisible_by_3 = None  # TODO: use filter + lambda

# 3c. Chain map and filter: get the squares of all odd numbers
# First filter for odd, then map to square
odd_squares = None  # TODO: combine filter and map

# 3d. Use map to convert a list of temperatures from Celsius to Fahrenheit
# Formula: F = C * 9/5 + 32
celsius_temps = [0, 20, 37, 100, -40]
fahrenheit_temps = None  # TODO: use map + lambda

# 3e. Use filter to get only words that are palindromes
words = ["racecar", "hello", "level", "python", "madam", "world", "civic"]
palindromes = None  # TODO: use filter + lambda (hint: word == word[::-1])

# Uncomment to verify:
# print("3a tripled:", tripled)
# print("3b divisible_by_3:", divisible_by_3)
# print("3c odd_squares:", odd_squares)
# print("3d fahrenheit:", fahrenheit_temps)
# print("3e palindromes:", palindromes)


# =============================================================================
# EXERCISE 4: enumerate() and zip() ⭐⭐
# =============================================================================
"""
Practice using enumerate() and zip() for cleaner iteration.
"""

# 4a. Use enumerate to create a numbered grocery list
#     Output format: "1. Milk", "2. Bread", etc.
groceries = ["Milk", "Bread", "Eggs", "Butter", "Cheese"]

def numbered_list(items):
    """Return a list of numbered strings like '1. Milk'."""
    # TODO: Use enumerate with start=1
    pass

# print("4a:", numbered_list(groceries))

# 4b. Use zip to create a list of full names from first and last names
first_names = ["John", "Jane", "Bob", "Alice"]
last_names = ["Smith", "Doe", "Johnson", "Williams"]

full_names = None  # TODO: use zip + list comprehension

# print("4b:", full_names)

# 4c. Use zip to calculate dot product of two vectors
#     Dot product of [a,b,c] and [x,y,z] = a*x + b*y + c*z
vec1 = [1, 2, 3]
vec2 = [4, 5, 6]

def dot_product(v1, v2):
    """Calculate the dot product of two vectors using zip."""
    # TODO: Use zip and sum
    pass

# print("4c dot product:", dot_product(vec1, vec2))  # Should be 32

# 4d. Use zip to transpose a matrix (rows become columns)
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

def transpose(m):
    """Transpose a matrix using zip."""
    # TODO: Use zip(*matrix) and convert to list of lists
    pass

# print("4d transposed:", transpose(matrix))

# 4e. Use enumerate and zip together:
#     Given parallel lists of students and scores, print a ranked report
students = ["Alice", "Bob", "Charlie", "Diana"]
scores = [92, 78, 85, 95]

def ranked_report(names, grades):
    """Print a ranked report (sorted by grade, highest first)."""
    # TODO:
    # 1. Zip names and grades together
    # 2. Sort by grade (descending)
    # 3. Use enumerate to add rank numbers
    # 4. Print each entry
    pass

# ranked_report(students, scores)


# =============================================================================
# EXERCISE 5: *args and **kwargs ⭐⭐
# =============================================================================
"""
Practice writing flexible functions with *args and **kwargs.
"""

# 5a. Write a function that returns the average of any number of arguments
def average(*args):
    """Return the average of all given numbers. Return 0 if no args."""
    # TODO
    pass

# print("5a average(1,2,3):", average(1, 2, 3))          # 2.0
# print("5a average(10,20,30,40):", average(10, 20, 30, 40))  # 25.0
# print("5a average():", average())                        # 0

# 5b. Write a function that builds an HTML tag
def html_tag(tag, content, **attrs):
    """
    Build an HTML tag string.
    
    Example:
        html_tag("a", "Click here", href="https://example.com", class_="btn")
        -> '<a href="https://example.com" class="btn">Click here</a>'
    
    Note: Replace underscores in attribute names with hyphens or remove
    trailing underscores (class_ -> class).
    """
    # TODO: Build the tag string using **attrs
    pass

# print("5b:", html_tag("a", "Click", href="https://example.com"))
# print("5b:", html_tag("div", "Hello", id="main", class_="container"))


# =============================================================================
# EXERCISE 6: Create a Simple Decorator ⭐⭐⭐
# =============================================================================
"""
Create the following decorators:
"""

import time

# 6a. Create a timer decorator that prints how long a function takes
def timer(func):
    """Decorator that prints the execution time of the function."""
    # TODO: Create a wrapper function that:
    # 1. Records start time
    # 2. Calls the original function
    # 3. Records end time
    # 4. Prints the elapsed time
    # 5. Returns the function's result
    pass

# @timer
# def slow_function():
#     time.sleep(0.5)
#     return "Done!"
# result = slow_function()  # Should print timing info

# 6b. Create a logger decorator that logs function calls
def call_logger(func):
    """
    Decorator that prints:
    - When the function is called (with its arguments)
    - What the function returned
    """
    # TODO
    pass

# @call_logger
# def multiply(a, b):
#     return a * b
# multiply(3, 7)  # Should print call info and return value

# 6c. Create a retry decorator that retries a function N times on exception
def retry(max_attempts=3):
    """
    Decorator factory that retries the function up to max_attempts times.
    If all attempts fail, raise the last exception.
    
    Hint: This is a decorator FACTORY — it returns a decorator.
    """
    # TODO: Three levels of nesting:
    # retry(max_attempts) -> decorator(func) -> wrapper(*args, **kwargs)
    pass

# attempt_count = 0
# @retry(max_attempts=3)
# def unreliable_function():
#     global attempt_count
#     attempt_count += 1
#     if attempt_count < 3:
#         raise ValueError(f"Attempt {attempt_count} failed!")
#     return "Success on attempt 3!"
# print(unreliable_function())


# =============================================================================
# EXERCISE 7: Matrix Operations with zip ⭐⭐⭐
# =============================================================================
"""
Implement matrix operations using zip, map, and comprehensions.
"""

def matrix_add(a, b):
    """
    Add two matrices element-wise.
    
    Example:
        [[1,2],[3,4]] + [[5,6],[7,8]] = [[6,8],[10,12]]
    
    Hint: Use zip to pair rows, then zip to pair elements within rows.
    """
    # TODO
    pass

def matrix_scalar_multiply(matrix, scalar):
    """
    Multiply every element in the matrix by a scalar.
    
    Example:
        [[1,2],[3,4]] * 3 = [[3,6],[9,12]]
    """
    # TODO: Use a nested list comprehension
    pass

def matrix_multiply(a, b):
    """
    Multiply two matrices (2D lists).
    
    For each element result[i][j], sum the products of row i of A and column j of B.
    
    Hint: 
    - Transpose B using zip(*b)
    - For each row in A and each column in transposed B, compute dot product
    """
    # TODO
    pass

# Test:
# A = [[1, 2], [3, 4]]
# B = [[5, 6], [7, 8]]
# print("Add:", matrix_add(A, B))          # [[6, 8], [10, 12]]
# print("Scalar:", matrix_scalar_multiply(A, 3))  # [[3, 6], [9, 12]]
# print("Multiply:", matrix_multiply(A, B))  # [[19, 22], [43, 50]]


# =============================================================================
# EXERCISE 8: Student Data Processing Pipeline ⭐⭐⭐
# =============================================================================
"""
Process student data using all intermediate Python concepts together.

Given a list of student dictionaries, perform the following operations:
"""

students = [
    {"name": "Alice", "grades": [92, 88, 95, 78], "age": 20},
    {"name": "Bob", "grades": [65, 72, 68, 70], "age": 22},
    {"name": "Charlie", "grades": [88, 91, 85, 94], "age": 21},
    {"name": "Diana", "grades": [45, 55, 60, 50], "age": 19},
    {"name": "Eve", "grades": [98, 95, 99, 97], "age": 20},
    {"name": "Frank", "grades": [70, 75, 72, 68], "age": 23},
]

# 8a. Use a list comprehension to add an "average" key to each student dict
# TODO: Create a new list where each student dict also has an "average" field

# 8b. Use filter to get only students with average >= 75 (honor roll)
# TODO

# 8c. Use sorted with a lambda to sort honor roll students by average (descending)
# TODO

# 8d. Use map to create a list of formatted report strings like:
#     "1. Eve (Avg: 97.25)"  (use enumerate for the ranking)
# TODO

# 8e. Use a dict comprehension to create a {name: letter_grade} mapping
#     A >= 90, B >= 80, C >= 70, D >= 60, F < 60
def get_letter_grade(avg):
    if avg >= 90: return "A"
    elif avg >= 80: return "B"
    elif avg >= 70: return "C"
    elif avg >= 60: return "D"
    else: return "F"

# TODO: Create grade_map = {"Alice": "A", "Bob": "C", ...}

# 8f. Use a generator to yield students one by one (for memory efficiency)
def student_generator(student_list):
    """Yield each student's name and average, one at a time."""
    # TODO: Use yield
    pass

# Uncomment to test:
# print("\n8f Generator output:")
# for name, avg in student_generator(students):
#     print(f"  {name}: {avg:.1f}")


print("\n✅ Complete the exercises above, then check solutions.py!")
