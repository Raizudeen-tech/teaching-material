"""
Phase 14: Intermediate Python — Code Examples
===============================================

This file demonstrates each intermediate Python concept with clear,
well-commented examples. Run the entire file to see all output.
"""

import time
import functools


# =============================================================================
# 1. LIST COMPREHENSIONS
# =============================================================================

print("=" * 60)
print("1. LIST COMPREHENSIONS")
print("=" * 60)

# --- Basic list comprehension ---
# Syntax: [expression for item in iterable]

# Traditional way: build a list of squares
squares_loop = []
for x in range(10):
    squares_loop.append(x ** 2)
print(f"Squares (loop):          {squares_loop}")

# Comprehension way: same result, one line
squares_comp = [x ** 2 for x in range(10)]
print(f"Squares (comprehension): {squares_comp}")

# --- With a condition (filtering) ---
# Syntax: [expression for item in iterable if condition]

# Only keep even squares
even_squares = [x ** 2 for x in range(10) if x % 2 == 0]
print(f"Even squares: {even_squares}")  # [0, 4, 16, 36, 64]

# --- Transforming strings ---
words = ["hello", "world", "python", "is", "awesome"]
upper_words = [word.upper() for word in words]
print(f"Uppercased: {upper_words}")

# Words with more than 3 characters
long_words = [word for word in words if len(word) > 3]
print(f"Long words: {long_words}")  # ['hello', 'world', 'python', 'awesome']

# --- With expression transformation AND condition ---
# Get the lengths of words that start with a vowel
vowel_lengths = [len(word) for word in words if word[0] in "aeiou"]
print(f"Vowel word lengths: {vowel_lengths}")  # [2, 7] for "is" and "awesome"

# --- Nested comprehension (use sparingly!) ---
# Flatten a 2D list
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [num for row in matrix for num in row]
print(f"Flattened matrix: {flat}")  # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# --- If-else in comprehension (note: goes BEFORE the for) ---
labels = ["even" if x % 2 == 0 else "odd" for x in range(6)]
print(f"Labels: {labels}")  # ['even', 'odd', 'even', 'odd', 'even', 'odd']

print()


# =============================================================================
# 2. DICTIONARY COMPREHENSIONS
# =============================================================================

print("=" * 60)
print("2. DICTIONARY COMPREHENSIONS")
print("=" * 60)

# --- Basic dict comprehension ---
# Syntax: {key_expr: value_expr for item in iterable}

# Number to square mapping
squares_dict = {x: x ** 2 for x in range(6)}
print(f"Squares dict: {squares_dict}")

# --- From two lists ---
fruits = ["apple", "banana", "cherry"]
prices = [1.20, 0.50, 2.00]
fruit_prices = {fruit: price for fruit, price in zip(fruits, prices)}
print(f"Fruit prices: {fruit_prices}")

# --- With filtering ---
# Only include expensive fruits
expensive = {fruit: price for fruit, price in zip(fruits, prices) if price > 1.0}
print(f"Expensive: {expensive}")  # {'apple': 1.2, 'cherry': 2.0}

# --- Inverting a dictionary ---
original = {"a": 1, "b": 2, "c": 3}
inverted = {v: k for k, v in original.items()}
print(f"Original: {original}")
print(f"Inverted: {inverted}")  # {1: 'a', 2: 'b', 3: 'c'}

# --- Word length dictionary ---
words = ["python", "java", "go", "rust", "javascript"]
word_lengths = {word: len(word) for word in words}
print(f"Word lengths: {word_lengths}")

# --- Set comprehension (bonus!) ---
# Syntax: {expression for item in iterable}
sentence = "hello world hello python world"
unique_words = {word for word in sentence.split()}
print(f"Unique words (set): {unique_words}")

print()


# =============================================================================
# 3. LAMBDA FUNCTIONS
# =============================================================================

print("=" * 60)
print("3. LAMBDA FUNCTIONS")
print("=" * 60)

# --- Basic lambda ---
# A lambda is an anonymous function: lambda arguments: expression

# Regular function
def add_regular(a, b):
    return a + b

# Lambda equivalent
add_lambda = lambda a, b: a + b

print(f"Regular: {add_regular(3, 5)}")   # 8
print(f"Lambda:  {add_lambda(3, 5)}")    # 8

# --- Lambdas are most useful when passed to other functions ---

# Sorting by custom criteria
students = [
    {"name": "Alice", "grade": 92},
    {"name": "Bob", "grade": 78},
    {"name": "Charlie", "grade": 85},
    {"name": "Diana", "grade": 95},
]

# Sort by grade (ascending)
by_grade = sorted(students, key=lambda s: s["grade"])
print(f"\nSorted by grade:")
for s in by_grade:
    print(f"  {s['name']}: {s['grade']}")

# Sort by name length
words = ["banana", "pie", "apple", "fig", "cherry"]
by_length = sorted(words, key=lambda w: len(w))
print(f"\nSorted by length: {by_length}")

# Sort by last character
by_last_char = sorted(words, key=lambda w: w[-1])
print(f"Sorted by last char: {by_last_char}")

# --- Lambda with multiple arguments ---
calculate = lambda x, y, op: x + y if op == "add" else x - y
print(f"\ncalculate(10, 3, 'add') = {calculate(10, 3, 'add')}")    # 13
print(f"calculate(10, 3, 'sub') = {calculate(10, 3, 'sub')}")       # 7

print()


# =============================================================================
# 4. map() FUNCTION
# =============================================================================

print("=" * 60)
print("4. map() FUNCTION")
print("=" * 60)

# map(function, iterable) — applies function to every item

numbers = [1, 2, 3, 4, 5]

# --- Double each number ---
doubled = list(map(lambda x: x * 2, numbers))
print(f"Doubled: {doubled}")  # [2, 4, 6, 8, 10]

# --- Convert to strings ---
str_numbers = list(map(str, numbers))
print(f"As strings: {str_numbers}")  # ['1', '2', '3', '4', '5']

# --- Using a named function with map ---
def fahrenheit_to_celsius(f):
    return round((f - 32) * 5 / 9, 1)

temps_f = [32, 68, 100, 212, 98.6]
temps_c = list(map(fahrenheit_to_celsius, temps_f))
print(f"Fahrenheit: {temps_f}")
print(f"Celsius:    {temps_c}")

# --- map with multiple iterables ---
# map can take multiple iterables if the function takes multiple arguments
a = [1, 2, 3]
b = [10, 20, 30]
sums = list(map(lambda x, y: x + y, a, b))
print(f"\nPairwise sums: {sums}")  # [11, 22, 33]

# --- Comparison: map vs comprehension ---
# These produce the same result:
result_map = list(map(lambda x: x ** 2, range(5)))
result_comp = [x ** 2 for x in range(5)]
print(f"\nmap result:           {result_map}")
print(f"comprehension result: {result_comp}")
# Comprehension is usually preferred for readability

print()


# =============================================================================
# 5. filter() FUNCTION
# =============================================================================

print("=" * 60)
print("5. filter() FUNCTION")
print("=" * 60)

# filter(function, iterable) — keeps items where function returns True

numbers = list(range(1, 21))
print(f"Numbers: {numbers}")

# --- Keep only even numbers ---
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Evens: {evens}")

# --- Keep only numbers greater than 10 ---
big = list(filter(lambda x: x > 10, numbers))
print(f"Greater than 10: {big}")

# --- Filter strings ---
words = ["hello", "", "world", "", "python", "  ", "code"]
non_empty = list(filter(lambda w: w.strip(), words))  # Remove empty/whitespace
print(f"\nNon-empty words: {non_empty}")

# --- Using a named function ---
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

primes = list(filter(is_prime, range(2, 30)))
print(f"Primes up to 30: {primes}")

# --- Chaining map and filter ---
# Get the squares of even numbers from 1-20
result = list(map(lambda x: x ** 2, filter(lambda x: x % 2 == 0, range(1, 21))))
print(f"\nSquares of evens: {result}")

# Same thing as a comprehension (much more readable!)
result_comp = [x ** 2 for x in range(1, 21) if x % 2 == 0]
print(f"Same (comprehension): {result_comp}")

print()


# =============================================================================
# 6. enumerate()
# =============================================================================

print("=" * 60)
print("6. enumerate()")
print("=" * 60)

fruits = ["apple", "banana", "cherry", "dragonfruit", "elderberry"]

# --- The WRONG way (but common in other languages) ---
print("Without enumerate:")
for i in range(len(fruits)):
    print(f"  {i}: {fruits[i]}")

# --- The RIGHT way (Pythonic!) ---
print("\nWith enumerate:")
for i, fruit in enumerate(fruits):
    print(f"  {i}: {fruit}")

# --- Starting from a different number ---
print("\nWith enumerate(start=1):")
for i, fruit in enumerate(fruits, start=1):
    print(f"  {i}. {fruit}")

# --- Practical example: find the index of an item ---
target = "cherry"
for i, fruit in enumerate(fruits):
    if fruit == target:
        print(f"\nFound '{target}' at index {i}")
        break

# --- Using enumerate with a comprehension ---
indexed = {i: fruit for i, fruit in enumerate(fruits)}
print(f"\nIndexed dict: {indexed}")

# --- Practical: number lines in text ---
text = """Python is great.
Learning is fun.
Practice makes perfect."""

print("\nNumbered lines:")
for line_num, line in enumerate(text.splitlines(), start=1):
    print(f"  Line {line_num}: {line}")

print()


# =============================================================================
# 7. zip()
# =============================================================================

print("=" * 60)
print("7. zip()")
print("=" * 60)

# zip() combines multiple iterables element by element

names = ["Alice", "Bob", "Charlie", "Diana"]
ages = [25, 30, 35, 28]
cities = ["New York", "London", "Paris", "Tokyo"]

# --- Basic zip ---
print("Combined with zip:")
for name, age, city in zip(names, ages, cities):
    print(f"  {name}, age {age}, from {city}")

# --- Create a dictionary from two lists ---
name_age_dict = dict(zip(names, ages))
print(f"\nName-age dict: {name_age_dict}")

# --- zip stops at the shortest iterable ---
short = [1, 2]
long = [10, 20, 30, 40, 50]
zipped = list(zip(short, long))
print(f"\nZip unequal lengths: {zipped}")  # Only [(1, 10), (2, 20)]

# --- Unzipping with zip(*...) ---
pairs = [("a", 1), ("b", 2), ("c", 3)]
letters, numbers = zip(*pairs)  # The * unpacks the list of tuples
print(f"\nUnzipped letters: {letters}")  # ('a', 'b', 'c')
print(f"Unzipped numbers: {numbers}")    # (1, 2, 3)

# --- Practical: transpose a matrix ---
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
transposed = [list(row) for row in zip(*matrix)]
print(f"\nOriginal matrix:")
for row in matrix:
    print(f"  {row}")
print(f"Transposed:")
for row in transposed:
    print(f"  {row}")

# --- Practical: parallel processing ---
products = ["Laptop", "Mouse", "Keyboard"]
quantities = [5, 50, 20]
prices = [999.99, 29.99, 79.99]

print(f"\nInventory Report:")
for product, qty, price in zip(products, quantities, prices):
    total = qty * price
    print(f"  {product:10} | Qty: {qty:3} | ${price:>7.2f} | Total: ${total:>9.2f}")

print()


# =============================================================================
# 8. *args AND **kwargs
# =============================================================================

print("=" * 60)
print("8. *args AND **kwargs")
print("=" * 60)

# --- *args: variable positional arguments (collected as a tuple) ---
def add_all(*args):
    """Add any number of numbers together."""
    print(f"  args = {args} (type: {type(args).__name__})")
    return sum(args)

print(f"add_all(1, 2): {add_all(1, 2)}")
print(f"add_all(1, 2, 3, 4, 5): {add_all(1, 2, 3, 4, 5)}")

# --- **kwargs: variable keyword arguments (collected as a dict) ---
def print_info(**kwargs):
    """Print any keyword arguments."""
    print(f"  kwargs = {kwargs} (type: {type(kwargs).__name__})")
    for key, value in kwargs.items():
        print(f"    {key}: {value}")

print("\nprint_info(name='Alice', age=25):")
print_info(name="Alice", age=25)

print("\nprint_info(city='NYC', job='Developer', level='Senior'):")
print_info(city="NYC", job="Developer", level="Senior")

# --- Combining regular, *args, and **kwargs ---
def flexible_function(required, *args, **kwargs):
    """Demonstrates all argument types together."""
    print(f"\n  required: {required}")
    print(f"  args: {args}")
    print(f"  kwargs: {kwargs}")

flexible_function("hello", 1, 2, 3, name="Alice", age=25)

# --- Practical: a custom print function ---
def debug_print(*args, prefix="DEBUG", separator=" | "):
    """A custom print function with a prefix."""
    message = separator.join(str(arg) for arg in args)
    print(f"[{prefix}] {message}")

debug_print("User logged in", "username=alice", "ip=192.168.1.1")
debug_print("Error occurred", prefix="ERROR")

# --- Passing *args and **kwargs to another function ---
def wrapper_example(*args, **kwargs):
    """A function that passes all args to another function."""
    print(f"  Wrapper received: args={args}, kwargs={kwargs}")
    # Could call another function: other_func(*args, **kwargs)

print("\nWrapper call:")
wrapper_example(1, 2, 3, x=10, y=20)

print()


# =============================================================================
# 9. DECORATORS (Basic)
# =============================================================================

print("=" * 60)
print("9. DECORATORS")
print("=" * 60)

# A decorator is a function that wraps another function to add behavior.
# Understanding: decorator(func) returns a new function.

# --- Example 1: A simple logging decorator ---
def logger(func):
    """Decorator that logs when a function is called."""
    def wrapper(*args, **kwargs):
        print(f"📝 Calling {func.__name__}({args}, {kwargs})")
        result = func(*args, **kwargs)
        print(f"📝 {func.__name__} returned: {result}")
        return result
    return wrapper

@logger
def add(a, b):
    return a + b

@logger
def greet(name):
    return f"Hello, {name}!"

result = add(3, 5)
print(f"Result: {result}\n")

result = greet("Alice")
print(f"Result: {result}\n")


# --- Example 2: A timer decorator ---
def timer(func):
    """Decorator that measures execution time."""
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        elapsed = end - start
        print(f"⏱️  {func.__name__} took {elapsed:.4f} seconds")
        return result
    return wrapper

@timer
def slow_sum(n):
    """Sum numbers from 1 to n (deliberately slow for demo)."""
    total = 0
    for i in range(n):
        total += i
    return total

result = slow_sum(1_000_000)
print(f"Sum result: {result}\n")


# --- Example 3: A repeat decorator with arguments ---
def repeat(times):
    """Decorator factory — returns a decorator that runs the function N times."""
    def decorator(func):
        def wrapper(*args, **kwargs):
            for i in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def say_hello(name):
    print(f"Hello, {name}!")

say_hello("World")
print()


# --- Example 4: Preserving function metadata with functools.wraps ---
def better_logger(func):
    """A decorator that preserves the original function's name and docstring."""
    @functools.wraps(func)  # This preserves __name__ and __doc__
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@better_logger
def documented_function():
    """This is my docstring."""
    return 42

print(f"Function name: {documented_function.__name__}")  # "documented_function"
print(f"Function doc: {documented_function.__doc__}")      # "This is my docstring."

print()


# =============================================================================
# 10. GENERATORS (Basic Intro with yield)
# =============================================================================

print("=" * 60)
print("10. GENERATORS")
print("=" * 60)

# A generator is a function that uses 'yield' instead of 'return'.
# It produces values one at a time, pausing between each yield.

# --- Basic generator ---
def countdown(n):
    """Generator that counts down from n to 1."""
    print(f"  Starting countdown from {n}")
    while n > 0:
        yield n         # Produce a value, then pause
        n -= 1          # This runs when the next value is requested
    print("  Countdown complete!")

print("Countdown generator:")
for num in countdown(5):
    print(f"  {num}...")

print()

# --- Generator vs list: memory efficiency ---
# List: creates ALL values in memory at once
numbers_list = [x ** 2 for x in range(10)]
print(f"List: {numbers_list}")
print(f"List size: all {len(numbers_list)} items in memory at once")

# Generator: creates values ONE at a time
numbers_gen = (x ** 2 for x in range(10))  # Note: () instead of []
print(f"\nGenerator: {numbers_gen}")
print(f"Generator produces values on demand:")
for value in numbers_gen:
    print(f"  Got: {value}", end="")
print()

# --- Practical generator: Fibonacci sequence ---
def fibonacci(limit):
    """Generate Fibonacci numbers up to a limit."""
    a, b = 0, 1
    while a <= limit:
        yield a
        a, b = b, a + b

print(f"\nFibonacci up to 100:")
fib_numbers = list(fibonacci(100))
print(f"  {fib_numbers}")

# --- Practical generator: reading chunks ---
def chunk_data(data, chunk_size):
    """Yield data in chunks of a given size."""
    for i in range(0, len(data), chunk_size):
        yield data[i:i + chunk_size]

data = list(range(1, 16))  # [1, 2, ..., 15]
print(f"\nData in chunks of 4:")
for chunk in chunk_data(data, 4):
    print(f"  Chunk: {chunk}")

# --- Generator with next() ---
def simple_gen():
    yield "first"
    yield "second"
    yield "third"

gen = simple_gen()
print(f"\nUsing next():")
print(f"  {next(gen)}")   # "first"
print(f"  {next(gen)}")   # "second"
print(f"  {next(gen)}")   # "third"
# next(gen) would raise StopIteration here

# --- Generator expression (like list comprehension but lazy) ---
# List comprehension: [expr for x in iterable]  — creates list immediately
# Generator expression: (expr for x in iterable) — creates values on demand

sum_of_squares = sum(x ** 2 for x in range(1000000))  # Memory-efficient!
print(f"\nSum of squares (0-999999): {sum_of_squares}")

print()
print("=" * 60)
print("End of Intermediate Python Examples!")
print("=" * 60)
