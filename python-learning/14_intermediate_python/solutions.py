"""
Phase 14: Intermediate Python — Solutions
==========================================

Full solutions for all exercises. Try solving them yourself first!
"""

import time
import functools


# =============================================================================
# EXERCISE 1 SOLUTION: List Comprehension Practice
# =============================================================================

print("=" * 60)
print("EXERCISE 1: List Comprehensions")
print("=" * 60)

# 1a. Cubes from 1 to 10
cubes = [x ** 3 for x in range(1, 11)]
print(f"1a cubes: {cubes}")

# 1b. Extract vowels from a string
text = "The quick brown fox jumps over the lazy dog"
vowels = [char for char in text if char.lower() in 'aeiou']
print(f"1b vowels: {vowels}")

# 1c. First letter of each word, uppercased
words = ["hello", "world", "python", "programming"]
initials = [word[0].upper() for word in words]
print(f"1c initials: {initials}")

# 1d. Flatten a list of lists
nested = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]
flat = [item for sublist in nested for item in sublist]
print(f"1d flat: {flat}")

# 1e. (number, square) tuples for even numbers 1-20
pairs = [(x, x ** 2) for x in range(1, 21) if x % 2 == 0]
print(f"1e pairs: {pairs}")

print()


# =============================================================================
# EXERCISE 2 SOLUTION: Dictionary Comprehension Practice
# =============================================================================

print("=" * 60)
print("EXERCISE 2: Dictionary Comprehensions")
print("=" * 60)

# 2a. Word to length mapping
words = ["python", "java", "javascript", "go", "rust", "swift"]
word_lengths = {word: len(word) for word in words}
print(f"2a word_lengths: {word_lengths}")

# 2b. Letter to ASCII code mapping for a-z
ascii_map = {chr(i): i for i in range(ord('a'), ord('z') + 1)}
print(f"2b ascii_map: {ascii_map}")

# 2c. Filter dictionary — keep values > 50
scores = {"Alice": 85, "Bob": 42, "Charlie": 91, "Diana": 37, "Eve": 68}
passing = {name: score for name, score in scores.items() if score > 50}
print(f"2c passing: {passing}")

# 2d. Swap keys and values
colors = {"red": "#FF0000", "green": "#00FF00", "blue": "#0000FF"}
hex_to_name = {v: k for k, v in colors.items()}
print(f"2d hex_to_name: {hex_to_name}")

print()


# =============================================================================
# EXERCISE 3 SOLUTION: Lambda, Map, and Filter
# =============================================================================

print("=" * 60)
print("EXERCISE 3: Lambda, Map, and Filter")
print("=" * 60)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15, 20, 25]

# 3a. Triple each number using map
tripled = list(map(lambda x: x * 3, numbers))
print(f"3a tripled: {tripled}")

# 3b. Keep only numbers divisible by 3
divisible_by_3 = list(filter(lambda x: x % 3 == 0, numbers))
print(f"3b divisible_by_3: {divisible_by_3}")

# 3c. Squares of all odd numbers (chain filter and map)
odd_squares = list(map(lambda x: x ** 2, filter(lambda x: x % 2 != 0, numbers)))
print(f"3c odd_squares: {odd_squares}")

# 3d. Celsius to Fahrenheit
celsius_temps = [0, 20, 37, 100, -40]
fahrenheit_temps = list(map(lambda c: c * 9/5 + 32, celsius_temps))
print(f"3d fahrenheit: {fahrenheit_temps}")

# 3e. Palindromes
words = ["racecar", "hello", "level", "python", "madam", "world", "civic"]
palindromes = list(filter(lambda w: w == w[::-1], words))
print(f"3e palindromes: {palindromes}")

print()


# =============================================================================
# EXERCISE 4 SOLUTION: enumerate() and zip()
# =============================================================================

print("=" * 60)
print("EXERCISE 4: enumerate() and zip()")
print("=" * 60)

# 4a. Numbered grocery list
groceries = ["Milk", "Bread", "Eggs", "Butter", "Cheese"]

def numbered_list(items):
    """Return a list of numbered strings like '1. Milk'."""
    return [f"{i}. {item}" for i, item in enumerate(items, start=1)]

print(f"4a: {numbered_list(groceries)}")

# 4b. Full names from first and last names
first_names = ["John", "Jane", "Bob", "Alice"]
last_names = ["Smith", "Doe", "Johnson", "Williams"]
full_names = [f"{first} {last}" for first, last in zip(first_names, last_names)]
print(f"4b: {full_names}")

# 4c. Dot product
vec1 = [1, 2, 3]
vec2 = [4, 5, 6]

def dot_product(v1, v2):
    """Calculate the dot product of two vectors using zip."""
    return sum(a * b for a, b in zip(v1, v2))

print(f"4c dot product: {dot_product(vec1, vec2)}")  # 32

# 4d. Transpose a matrix
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

def transpose(m):
    """Transpose a matrix using zip."""
    return [list(row) for row in zip(*m)]

print(f"4d transposed: {transpose(matrix)}")

# 4e. Ranked report
students_ex = ["Alice", "Bob", "Charlie", "Diana"]
scores_ex = [92, 78, 85, 95]

def ranked_report(names, grades):
    """Print a ranked report (sorted by grade, highest first)."""
    # Zip, sort, enumerate
    combined = sorted(zip(names, grades), key=lambda x: x[1], reverse=True)
    print("  Rank | Student    | Grade")
    print("  " + "-" * 30)
    for rank, (name, grade) in enumerate(combined, start=1):
        print(f"  {rank:4} | {name:10} | {grade}")

print("4e:")
ranked_report(students_ex, scores_ex)

print()


# =============================================================================
# EXERCISE 5 SOLUTION: *args and **kwargs
# =============================================================================

print("=" * 60)
print("EXERCISE 5: *args and **kwargs")
print("=" * 60)

# 5a. Average of any number of arguments
def average(*args):
    """Return the average of all given numbers. Return 0 if no args."""
    if not args:
        return 0
    return sum(args) / len(args)

print(f"5a average(1,2,3): {average(1, 2, 3)}")
print(f"5a average(10,20,30,40): {average(10, 20, 30, 40)}")
print(f"5a average(): {average()}")

# 5b. HTML tag builder
def html_tag(tag, content, **attrs):
    """Build an HTML tag string."""
    # Process attribute names: remove trailing underscores (class_ -> class)
    attr_parts = []
    for key, value in attrs.items():
        clean_key = key.rstrip("_")  # Remove trailing underscore
        attr_parts.append(f'{clean_key}="{value}"')

    if attr_parts:
        attrs_str = " " + " ".join(attr_parts)
    else:
        attrs_str = ""

    return f"<{tag}{attrs_str}>{content}</{tag}>"

print(f"5b: {html_tag('a', 'Click', href='https://example.com')}")
print(f"5b: {html_tag('div', 'Hello', id='main', class_='container')}")

print()


# =============================================================================
# EXERCISE 6 SOLUTION: Decorators
# =============================================================================

print("=" * 60)
print("EXERCISE 6: Decorators")
print("=" * 60)

# 6a. Timer decorator
def timer(func):
    """Decorator that prints the execution time of the function."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        elapsed = end - start
        print(f"⏱️  {func.__name__} took {elapsed:.4f} seconds")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(0.1)  # Using 0.1s instead of 0.5s for faster testing
    return "Done!"

print("6a Timer decorator:")
result = slow_function()
print(f"  Result: {result}")

# 6b. Logger decorator
def call_logger(func):
    """Decorator that logs function calls and return values."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        args_str = ", ".join([repr(a) for a in args])
        kwargs_str = ", ".join([f"{k}={v!r}" for k, v in kwargs.items()])
        all_args = ", ".join(filter(None, [args_str, kwargs_str]))
        print(f"📝 Calling {func.__name__}({all_args})")
        result = func(*args, **kwargs)
        print(f"📝 {func.__name__} returned: {result!r}")
        return result
    return wrapper

@call_logger
def multiply(a, b):
    return a * b

print("\n6b Logger decorator:")
multiply(3, 7)

# 6c. Retry decorator
def retry(max_attempts=3):
    """Decorator factory that retries the function up to max_attempts times."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    print(f"  ⚠️ Attempt {attempt}/{max_attempts} failed: {e}")
            raise last_exception
        return wrapper
    return decorator

attempt_count = 0

@retry(max_attempts=3)
def unreliable_function():
    global attempt_count
    attempt_count += 1
    if attempt_count < 3:
        raise ValueError(f"Attempt {attempt_count} failed!")
    return "Success on attempt 3!"

print("\n6c Retry decorator:")
print(f"  Result: {unreliable_function()}")

print()


# =============================================================================
# EXERCISE 7 SOLUTION: Matrix Operations with zip
# =============================================================================

print("=" * 60)
print("EXERCISE 7: Matrix Operations")
print("=" * 60)

def matrix_add(a, b):
    """Add two matrices element-wise."""
    return [
        [x + y for x, y in zip(row_a, row_b)]
        for row_a, row_b in zip(a, b)
    ]

def matrix_scalar_multiply(matrix, scalar):
    """Multiply every element in the matrix by a scalar."""
    return [
        [element * scalar for element in row]
        for row in matrix
    ]

def matrix_multiply(a, b):
    """Multiply two matrices."""
    # Transpose B so columns become rows
    b_transposed = list(zip(*b))
    return [
        [sum(x * y for x, y in zip(row_a, col_b)) for col_b in b_transposed]
        for row_a in a
    ]

A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]

print(f"Matrix A: {A}")
print(f"Matrix B: {B}")
print(f"Add: {matrix_add(A, B)}")               # [[6, 8], [10, 12]]
print(f"Scalar (A*3): {matrix_scalar_multiply(A, 3)}")  # [[3, 6], [9, 12]]
print(f"Multiply: {matrix_multiply(A, B)}")       # [[19, 22], [43, 50]]

print()


# =============================================================================
# EXERCISE 8 SOLUTION: Student Data Processing Pipeline
# =============================================================================

print("=" * 60)
print("EXERCISE 8: Student Data Pipeline")
print("=" * 60)

students = [
    {"name": "Alice", "grades": [92, 88, 95, 78], "age": 20},
    {"name": "Bob", "grades": [65, 72, 68, 70], "age": 22},
    {"name": "Charlie", "grades": [88, 91, 85, 94], "age": 21},
    {"name": "Diana", "grades": [45, 55, 60, 50], "age": 19},
    {"name": "Eve", "grades": [98, 95, 99, 97], "age": 20},
    {"name": "Frank", "grades": [70, 75, 72, 68], "age": 23},
]

# 8a. Add "average" key to each student
students_with_avg = [
    {**s, "average": sum(s["grades"]) / len(s["grades"])}
    for s in students
]
print("8a. Students with averages:")
for s in students_with_avg:
    print(f"  {s['name']}: {s['average']:.2f}")

# 8b. Filter for honor roll (average >= 75)
honor_roll = list(filter(lambda s: s["average"] >= 75, students_with_avg))
print(f"\n8b. Honor roll: {[s['name'] for s in honor_roll]}")

# 8c. Sort honor roll by average (descending)
honor_roll_sorted = sorted(honor_roll, key=lambda s: s["average"], reverse=True)
print(f"8c. Sorted: {[f'{s[\"name\"]} ({s[\"average\"]:.1f})' for s in honor_roll_sorted]}")

# 8d. Create ranked report strings
ranked = [
    f"{rank}. {s['name']} (Avg: {s['average']:.2f})"
    for rank, s in enumerate(honor_roll_sorted, start=1)
]
print(f"\n8d. Ranked report:")
for line in ranked:
    print(f"  {line}")

# 8e. Name to letter grade mapping
def get_letter_grade(avg):
    if avg >= 90: return "A"
    elif avg >= 80: return "B"
    elif avg >= 70: return "C"
    elif avg >= 60: return "D"
    else: return "F"

grade_map = {s["name"]: get_letter_grade(s["average"]) for s in students_with_avg}
print(f"\n8e. Grade map: {grade_map}")

# 8f. Student generator
def student_generator(student_list):
    """Yield each student's name and average, one at a time."""
    for student in student_list:
        avg = sum(student["grades"]) / len(student["grades"])
        yield student["name"], avg

print("\n8f. Generator output:")
for name, avg in student_generator(students):
    print(f"  {name}: {avg:.1f}")

print()
print("=" * 60)
print("All solutions complete! ✅")
print("=" * 60)
