"""
Phase 8: Collections - Code Examples
======================================
This file demonstrates Lists, Tuples, Sets, and Dictionaries
with clear, well-commented examples.
"""

# ============================================================
# PART 1: LISTS
# ============================================================
print("=" * 60)
print("PART 1: LISTS")
print("=" * 60)
print()

# --- Creating Lists ---
print("--- Creating Lists ---")
fruits = ["apple", "banana", "cherry", "mango"]
numbers = [10, 20, 30, 40, 50]
mixed = [1, "hello", 3.14, True]  # Can mix types (but rarely should)
empty = []

print(f"fruits:  {fruits}")
print(f"numbers: {numbers}")
print(f"mixed:   {mixed}")
print(f"empty:   {empty}")
print()

# --- Accessing Elements (Indexing) ---
print("--- Indexing ---")
print(f"fruits[0]   = '{fruits[0]}'")     # First element
print(f"fruits[-1]  = '{fruits[-1]}'")    # Last element
print(f"fruits[1:3] = {fruits[1:3]}")     # Slicing
print()

# --- Adding Elements ---
print("--- Adding Elements ---")
fruits.append("grape")          # Add to end
print(f"After append('grape'):     {fruits}")

fruits.insert(1, "blueberry")   # Insert at index 1
print(f"After insert(1, 'blueberry'): {fruits}")

fruits.extend(["kiwi", "pear"])  # Add multiple items
print(f"After extend(['kiwi','pear']): {fruits}")
print()

# --- Removing Elements ---
print("--- Removing Elements ---")
fruits.remove("blueberry")      # Remove by value (first occurrence)
print(f"After remove('blueberry'): {fruits}")

popped = fruits.pop()            # Remove and return last item
print(f"After pop(): {fruits}  (popped: '{popped}')")

popped_first = fruits.pop(0)     # Remove and return item at index 0
print(f"After pop(0): {fruits}  (popped: '{popped_first}')")
print()

# --- Sorting ---
print("--- Sorting ---")
nums = [64, 25, 12, 22, 11]
print(f"Original:   {nums}")

nums.sort()                      # Sort ascending (modifies in place)
print(f"Sorted:     {nums}")

nums.sort(reverse=True)          # Sort descending
print(f"Descending: {nums}")

# sorted() returns a NEW list (doesn't modify original)
original = [3, 1, 4, 1, 5, 9]
sorted_copy = sorted(original)
print(f"\noriginal:    {original}")
print(f"sorted():    {sorted_copy}")
print(f"original unchanged: {original}")
print()

# --- Other Useful Operations ---
print("--- Other Operations ---")
colors = ["red", "blue", "green", "blue", "red", "blue"]
print(f"List: {colors}")
print(f"  len():        {len(colors)}")
print(f"  count('blue'):{colors.count('blue')}")
print(f"  index('green'):{colors.index('green')}")
print(f"  'red' in list: {'red' in colors}")

# Reverse
colors.reverse()
print(f"  reversed:     {colors}")
print()

# --- List Iteration ---
print("--- Iterating Over Lists ---")
scores = [95, 88, 72, 64, 91]

# Method 1: Simple loop
print("Scores:")
for score in scores:
    status = "Pass" if score >= 70 else "Fail"
    print(f"  {score} → {status}")

# Method 2: With index using enumerate
print("\nWith index:")
for i, score in enumerate(scores, start=1):
    print(f"  Student {i}: {score}")
print()

# --- List Comprehension (Preview) ---
print("--- List Comprehension ---")
# Create a list of squares
squares = [x ** 2 for x in range(1, 11)]
print(f"Squares 1-10: {squares}")

# Filter even numbers
evens = [x for x in range(1, 21) if x % 2 == 0]
print(f"Evens 1-20:   {evens}")

# Transform: uppercase fruits
fruit_list = ["apple", "banana", "cherry"]
upper_fruits = [f.upper() for f in fruit_list]
print(f"Uppercase:    {upper_fruits}")

print()

# ============================================================
# PART 2: TUPLES
# ============================================================
print("=" * 60)
print("PART 2: TUPLES")
print("=" * 60)
print()

# --- Creating Tuples ---
print("--- Creating Tuples ---")
coordinates = (10, 20)
rgb_red = (255, 0, 0)
single = (42,)           # Single-item tuple — comma is required!
not_a_tuple = (42)        # This is just the number 42
empty_tuple = ()

print(f"coordinates:  {coordinates}  (type: {type(coordinates).__name__})")
print(f"rgb_red:      {rgb_red}")
print(f"single:       {single}  (type: {type(single).__name__})")
print(f"not_a_tuple:  {not_a_tuple}  (type: {type(not_a_tuple).__name__})")
print()

# --- Accessing Elements ---
print("--- Accessing Tuple Elements ---")
months = ("Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")
print(f"First month:  {months[0]}")
print(f"Last month:   {months[-1]}")
print(f"Q1 months:    {months[:3]}")
print(f"Length:        {len(months)}")
print()

# --- Tuple Immutability ---
print("--- Tuple Immutability ---")
point = (5, 10)
print(f"point = {point}")
# point[0] = 99  # ❌ This would raise TypeError!
print("Cannot modify tuple elements (immutable)!")
# But you can create a new tuple:
new_point = (99,) + point[1:]
print(f"New tuple: {new_point}")
print()

# --- Tuple Unpacking ---
print("--- Tuple Unpacking ---")

# Basic unpacking
person = ("Alice", 25, "New York")
name, age, city = person
print(f"Name: {name}, Age: {age}, City: {city}")

# Swap values
a, b = 10, 20
print(f"Before swap: a={a}, b={b}")
a, b = b, a
print(f"After swap:  a={a}, b={b}")

# Extended unpacking with *
first, *middle, last = [1, 2, 3, 4, 5]
print(f"\nfirst={first}, middle={middle}, last={last}")

# Unpacking in loops
students = [("Alice", 95), ("Bob", 87), ("Charlie", 72)]
print("\nStudent scores:")
for name, score in students:
    print(f"  {name}: {score}")

print()

# ============================================================
# PART 3: SETS
# ============================================================
print("=" * 60)
print("PART 3: SETS")
print("=" * 60)
print()

# --- Creating Sets ---
print("--- Creating Sets ---")
colors = {"red", "green", "blue"}
numbers_set = {1, 2, 3, 4, 5}
empty_set = set()  # NOT {} — that's an empty dictionary!

print(f"colors: {colors}")
print(f"numbers: {numbers_set}")
print(f"empty set: {empty_set} (type: {type(empty_set).__name__})")
print()

# --- Automatic Duplicate Removal ---
print("--- Duplicate Removal ---")
with_dupes = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
unique = set(with_dupes)
print(f"List with duplicates: {with_dupes}")
print(f"As a set (unique):    {unique}")
print(f"Back to sorted list:  {sorted(unique)}")
print()

# --- Adding and Removing ---
print("--- Adding and Removing ---")
fruits_set = {"apple", "banana"}
print(f"Original: {fruits_set}")

fruits_set.add("cherry")
print(f"add('cherry'):   {fruits_set}")

fruits_set.add("banana")  # Duplicate — no effect!
print(f"add('banana'):   {fruits_set}  (no duplicate added)")

fruits_set.discard("apple")
print(f"discard('apple'):{fruits_set}")

fruits_set.discard("mango")  # No error even though mango isn't in set
print(f"discard('mango'):{fruits_set}  (no error)")
print()

# --- Set Operations ---
print("--- Set Operations ---")
python_devs = {"Alice", "Bob", "Charlie", "Diana"}
java_devs = {"Charlie", "Diana", "Eve", "Frank"}

print(f"Python devs: {python_devs}")
print(f"Java devs:   {java_devs}")
print()

# Union — all developers
all_devs = python_devs | java_devs  # or python_devs.union(java_devs)
print(f"Union (all devs):         {all_devs}")

# Intersection — developers who know both
both = python_devs & java_devs  # or python_devs.intersection(java_devs)
print(f"Intersection (both):      {both}")

# Difference — Python-only developers
python_only = python_devs - java_devs  # or python_devs.difference(java_devs)
print(f"Difference (Python only): {python_only}")

# Symmetric difference — know exactly one language
one_language = python_devs ^ java_devs
print(f"Symmetric diff (one only):{one_language}")

# Subset and superset
print(f"\n{'Charlie', 'Diana'} is subset of python_devs: {{'Charlie', 'Diana'}.issubset(python_devs)}")

print()

# ============================================================
# PART 4: DICTIONARIES
# ============================================================
print("=" * 60)
print("PART 4: DICTIONARIES")
print("=" * 60)
print()

# --- Creating Dictionaries ---
print("--- Creating Dictionaries ---")
person = {
    "name": "Alice",
    "age": 25,
    "city": "New York",
    "hobbies": ["reading", "coding", "hiking"]
}
print(f"person: {person}")
print()

# --- Accessing Values ---
print("--- Accessing Values ---")
print(f"person['name']:    {person['name']}")
print(f"person.get('age'): {person.get('age')}")

# get() with default value — safe access
print(f"person.get('phone', 'N/A'): {person.get('phone', 'N/A')}")
# person['phone'] would raise KeyError!
print()

# --- Adding and Updating ---
print("--- Adding and Updating ---")
person["email"] = "alice@example.com"  # Add new key
person["age"] = 26                      # Update existing key
print(f"After adding email and updating age:")
print(f"  {person}")

# update() — update multiple at once
person.update({"city": "Boston", "phone": "555-0123"})
print(f"After update():")
print(f"  {person}")
print()

# --- Removing ---
print("--- Removing ---")
removed_phone = person.pop("phone")
print(f"pop('phone'): removed '{removed_phone}'")
print(f"  {person}")

del person["email"]
print(f"del person['email']:")
print(f"  {person}")
print()

# --- Checking Keys ---
print("--- Checking Keys ---")
print(f"'name' in person: {'name' in person}")      # True
print(f"'phone' in person: {'phone' in person}")     # False
print()

# --- Iterating Over Dictionaries ---
print("--- Iterating Over Dictionaries ---")
student = {"name": "Bob", "age": 22, "grade": "A", "gpa": 3.8}

print("Keys:")
for key in student:
    print(f"  {key}")

print("Values:")
for value in student.values():
    print(f"  {value}")

print("Key-Value pairs:")
for key, value in student.items():
    print(f"  {key}: {value}")
print()

# --- Nested Dictionaries ---
print("--- Nested Dictionaries ---")
classroom = {
    "Alice": {
        "age": 20,
        "grades": {"math": 95, "science": 88, "english": 92},
    },
    "Bob": {
        "age": 22,
        "grades": {"math": 78, "science": 85, "english": 90},
    },
    "Charlie": {
        "age": 21,
        "grades": {"math": 92, "science": 95, "english": 87},
    },
}

print("Student Report Card:")
for name, info in classroom.items():
    grades = info["grades"]
    avg = sum(grades.values()) / len(grades)
    print(f"\n  {name} (age {info['age']}):")
    for subject, score in grades.items():
        print(f"    {subject:10}: {score}")
    print(f"    {'Average':10}: {avg:.1f}")

print()

# --- Dictionary Comprehension (Preview) ---
print("--- Dictionary Comprehension ---")
# Square numbers dictionary
squares_dict = {x: x**2 for x in range(1, 6)}
print(f"Squares: {squares_dict}")

# Filtering
scores_dict = {"Alice": 95, "Bob": 67, "Charlie": 82, "Diana": 45}
passing = {name: score for name, score in scores_dict.items() if score >= 70}
print(f"All:     {scores_dict}")
print(f"Passing: {passing}")

print()

# ============================================================
# PRACTICAL EXAMPLE: Mini Contact Book
# ============================================================
print("=" * 60)
print("PRACTICAL: Mini Contact Book Demo")
print("=" * 60)
print()

contacts = {}

# Adding contacts
contacts["Alice"] = {"phone": "555-0101", "email": "alice@mail.com"}
contacts["Bob"] = {"phone": "555-0102", "email": "bob@mail.com"}
contacts["Charlie"] = {"phone": "555-0103", "email": "charlie@mail.com"}

# Display all contacts
print("All Contacts:")
for name, info in contacts.items():
    print(f"  📇 {name}")
    print(f"     Phone: {info['phone']}")
    print(f"     Email: {info['email']}")

# Search for a contact
print()
search_name = "Bob"
if search_name in contacts:
    info = contacts[search_name]
    print(f"Found {search_name}: Phone={info['phone']}, Email={info['email']}")
else:
    print(f"{search_name} not found.")

# Delete a contact
del contacts["Charlie"]
print(f"\nAfter deleting Charlie: {list(contacts.keys())}")

print()
print("=" * 60)
print("End of Examples! Now try the exercises.")
print("=" * 60)
