"""
Phase 7: Strings - Code Examples
=================================
This file demonstrates all string concepts with clear,
well-commented examples. Run this file to see the output.
"""

# ============================================================
# EXAMPLE 1: Creating Strings
# ============================================================
print("=" * 50)
print("EXAMPLE 1: Creating Strings")
print("=" * 50)

# Single quotes
name = 'Alice'
print(f"Single quotes: {name}")

# Double quotes — identical to single quotes
greeting = "Hello, World!"
print(f"Double quotes: {greeting}")

# Use double quotes when string contains an apostrophe
sentence = "It's a beautiful day!"
print(f"With apostrophe: {sentence}")

# Use single quotes when string contains double quotes
dialog = 'She said "Hello!" to everyone.'
print(f"With double quotes: {dialog}")

# Triple quotes — multi-line strings
poem = """Roses are red,
Violets are blue,
Python is awesome,
And so are you!"""
print(f"Multi-line string:\n{poem}")

# Empty string
empty = ""
print(f"Empty string: '{empty}' (length: {len(empty)})")

print()


# ============================================================
# EXAMPLE 2: String Indexing
# ============================================================
print("=" * 50)
print("EXAMPLE 2: String Indexing")
print("=" * 50)

word = "Python"
print(f"Word: '{word}'")
print()

# Positive indexing (left to right, starting from 0)
print("Positive indexing:")
print(f"  word[0] = '{word[0]}'  (first character)")
print(f"  word[1] = '{word[1]}'")
print(f"  word[2] = '{word[2]}'")
print(f"  word[5] = '{word[5]}'  (last character)")

# Show all indices
print(f"\n  Index map for '{word}':")
print(f"  Characters: ", end="")
for char in word:
    print(f" {char} ", end="")
print(f"\n  Positive:   ", end="")
for i in range(len(word)):
    print(f" {i} ", end="")
print(f"\n  Negative:   ", end="")
for i in range(-len(word), 0):
    print(f"{i} ", end="")
print()

# Negative indexing (right to left, starting from -1)
print(f"\nNegative indexing:")
print(f"  word[-1] = '{word[-1]}'  (last character)")
print(f"  word[-2] = '{word[-2]}'  (second to last)")
print(f"  word[-6] = '{word[-6]}'  (first character)")

print()


# ============================================================
# EXAMPLE 3: String Slicing
# ============================================================
print("=" * 50)
print("EXAMPLE 3: String Slicing")
print("=" * 50)

text = "Hello, World!"
print(f"Text: '{text}'")
print()

# Basic slicing: text[start:stop]
print("Basic slicing:")
print(f"  text[0:5]   = '{text[0:5]}'")    # 'Hello'
print(f"  text[7:12]  = '{text[7:12]}'")    # 'World'
print(f"  text[:5]    = '{text[:5]}'")      # 'Hello' (from start)
print(f"  text[7:]    = '{text[7:]}'")      # 'World!' (to end)
print(f"  text[:]     = '{text[:]}'")       # Full copy

# Slicing with step: text[start:stop:step]
print(f"\nSlicing with step:")
print(f"  text[::2]   = '{text[::2]}'")     # Every 2nd character
print(f"  text[::3]   = '{text[::3]}'")     # Every 3rd character
print(f"  text[::-1]  = '{text[::-1]}'")    # Reversed!

# Negative index slicing
print(f"\nNegative slicing:")
print(f"  text[-6:-1] = '{text[-6:-1]}'")   # 'World'
print(f"  text[-6:]   = '{text[-6:]}'")     # 'World!'

print()


# ============================================================
# EXAMPLE 4: String Immutability
# ============================================================
print("=" * 50)
print("EXAMPLE 4: String Immutability")
print("=" * 50)

original = "Hello"
print(f"Original: '{original}'")

# This would cause an error:
# original[0] = "J"  # TypeError: 'str' does not support item assignment

# Instead, create a new string:
modified = "J" + original[1:]
print(f"Modified: '{modified}'")
print(f"Original unchanged: '{original}'")  # Original is still "Hello"

# Using replace() — also returns a NEW string
replaced = original.replace("H", "J")
print(f"Replaced: '{replaced}'")
print(f"Original still: '{original}'")

print()


# ============================================================
# EXAMPLE 5: Case Methods
# ============================================================
print("=" * 50)
print("EXAMPLE 5: Case Methods")
print("=" * 50)

text = "hello WORLD, Welcome to Python"
print(f"Original:    '{text}'")
print(f"upper():     '{text.upper()}'")
print(f"lower():     '{text.lower()}'")
print(f"title():     '{text.title()}'")
print(f"capitalize():'{text.capitalize()}'")
print(f"swapcase():  '{text.swapcase()}'")

print()


# ============================================================
# EXAMPLE 6: Search Methods
# ============================================================
print("=" * 50)
print("EXAMPLE 6: Search Methods")
print("=" * 50)

text = "Python is fun. Python is powerful. Python is everywhere."
print(f"Text: '{text}'")
print()

# find() — returns index of first occurrence, -1 if not found
print(f"find('Python'):     {text.find('Python')}")       # 0
print(f"find('Python', 5):  {text.find('Python', 5)}")    # 15
print(f"find('Java'):       {text.find('Java')}")          # -1

# count() — counts occurrences
print(f"count('Python'):    {text.count('Python')}")       # 3
print(f"count('is'):        {text.count('is')}")           # 3

# startswith() and endswith()
print(f"startswith('Python'): {text.startswith('Python')}")  # True
print(f"endswith('where.'):   {text.endswith('where.')}")  # False
print(f"endswith('everywhere.'): {text.endswith('everywhere.')}")  # True

# 'in' operator — check if substring exists
print(f"'fun' in text:      {'fun' in text}")              # True
print(f"'boring' in text:   {'boring' in text}")           # False

print()


# ============================================================
# EXAMPLE 7: Modification Methods
# ============================================================
print("=" * 50)
print("EXAMPLE 7: Modification Methods")
print("=" * 50)

# strip() — remove whitespace from both ends
messy = "   Hello World   "
print(f"Original:  '{messy}'")
print(f"strip():   '{messy.strip()}'")
print(f"lstrip():  '{messy.lstrip()}'")
print(f"rstrip():  '{messy.rstrip()}'")
print()

# strip() with specific characters
url = "###www.example.com###"
print(f"strip('#'): '{url.strip('#')}'")  # 'www.example.com'
print()

# replace() — replace substrings
sentence = "I love Java. Java is great."
print(f"Original:  '{sentence}'")
print(f"replace():  '{sentence.replace('Java', 'Python')}'")
# Replace only first occurrence
print(f"replace(n=1): '{sentence.replace('Java', 'Python', 1)}'")
print()

# split() — split string into a list
csv_data = "apple,banana,cherry,mango"
fruits = csv_data.split(",")
print(f"split(','):  {fruits}")

# Split by spaces (default)
words = "Hello World Python".split()
print(f"split():     {words}")
print()

# join() — join list elements into a string
colors = ["red", "green", "blue"]
joined = ", ".join(colors)
print(f"join(', '):  '{joined}'")

path_parts = ["home", "user", "documents"]
path = "/".join(path_parts)
print(f"join('/'):   '{path}'")

print()


# ============================================================
# EXAMPLE 8: Checking Methods
# ============================================================
print("=" * 50)
print("EXAMPLE 8: Checking Methods (is...)")
print("=" * 50)

test_strings = [
    ("hello", "isalpha()"),
    ("hello123", "isalnum()"),
    ("12345", "isdigit()"),
    ("hello", "islower()"),
    ("HELLO", "isupper()"),
    ("   ", "isspace()"),
    ("Hello World", "istitle()"),
]

for text, method_name in test_strings:
    result = eval(f"'{text}'.{method_name}")
    print(f"  '{text}'.{method_name:12} → {result}")

print()

# Practical use — input validation
print("Practical use — validating a phone number:")
phone = "1234567890"
if phone.isdigit() and len(phone) == 10:
    print(f"  '{phone}' is a valid 10-digit phone number ✓")
else:
    print(f"  '{phone}' is NOT a valid phone number ✗")

print()


# ============================================================
# EXAMPLE 9: String Formatting
# ============================================================
print("=" * 50)
print("EXAMPLE 9: String Formatting")
print("=" * 50)

name = "Alice"
age = 28
score = 95.678

# f-strings (RECOMMENDED — Python 3.6+)
print("f-strings:")
print(f"  Name: {name}, Age: {age}")
print(f"  Next year: {age + 1}")
print(f"  Name uppercase: {name.upper()}")
print(f"  Score (2 decimal): {score:.2f}")
print(f"  Large number: {1000000:,}")
print(f"  Percentage: {0.856:.1%}")  # 85.6%
print()

# Alignment with f-strings
print("Alignment:")
items = [("Apple", 1.50), ("Banana", 0.75), ("Cherry", 3.20)]
print(f"  {'Item':<12} {'Price':>8}")
print(f"  {'-'*12} {'-'*8}")
for item, price in items:
    print(f"  {item:<12} ${price:>7.2f}")
print()

# .format() method
print(".format() method:")
print("  Hello, {}! You are {} years old.".format(name, age))
print("  {1} is {0} years old.".format(age, name))
print("  {n} scored {s:.1f}%.".format(n=name, s=score))

print()


# ============================================================
# EXAMPLE 10: Escape Characters
# ============================================================
print("=" * 50)
print("EXAMPLE 10: Escape Characters")
print("=" * 50)

# Newline
print("Line 1\nLine 2\nLine 3")
print()

# Tab
print("Name\tAge\tCity")
print("Alice\t28\tNew York")
print("Bob\t35\tLondon")
print()

# Backslash
print("File path: C:\\Users\\Alice\\Documents")
print()

# Quotes inside strings
print("She said \"Hello!\" to everyone.")
print('He replied \'Hey there!\'')
print()

# Raw strings — ignore escape characters
print("Normal:  C:\\new_folder\\test")  # \n creates newline
print(r"Raw:     C:\new_folder\test")   # r prefix — treats as literal

print()


# ============================================================
# EXAMPLE 11: String Concatenation and Repetition
# ============================================================
print("=" * 50)
print("EXAMPLE 11: Concatenation and Repetition")
print("=" * 50)

# Concatenation with +
first_name = "John"
last_name = "Doe"
full_name = first_name + " " + last_name
print(f"Concatenation: '{full_name}'")

# Repetition with *
separator = "-" * 40
print(f"Repetition: {separator}")

border = "=*" * 20
print(f"Pattern: {border}")

# Building strings in a loop
word = ""
for char in "HELLO":
    word += char
    print(f"  Building: '{word}'")

print()


# ============================================================
# EXAMPLE 12: Practical — Processing Text
# ============================================================
print("=" * 50)
print("EXAMPLE 12: Practical Text Processing")
print("=" * 50)

paragraph = """  Python is a versatile programming language. 
It was created by Guido van Rossum. Python is used in web development,
data science, artificial intelligence, and more. Python emphasizes 
readability and simplicity.  """

# Clean up the text
clean_text = paragraph.strip()

# Count words
words = clean_text.split()
word_count = len(words)
print(f"Word count: {word_count}")

# Count sentences (roughly, by periods)
sentence_count = clean_text.count(".")
print(f"Sentence count: {sentence_count}")

# Count specific word
python_count = clean_text.lower().count("python")
print(f"'Python' appears: {python_count} times")

# Find and replace
updated = clean_text.replace("Python", "🐍 Python")
print(f"\nUpdated text:\n{updated}")

# Get unique words (lowercase, without punctuation)
unique_words = set()
for word in words:
    # Remove punctuation and convert to lowercase
    clean_word = word.strip(".,!?;:").lower()
    if clean_word:
        unique_words.add(clean_word)
print(f"\nUnique words ({len(unique_words)}): {sorted(unique_words)[:10]}...")

print()

print("=" * 50)
print("End of Examples! Now try the exercises.")
print("=" * 50)
