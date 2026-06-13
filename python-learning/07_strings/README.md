# Phase 7: Strings

## What You'll Learn

Strings are everywhere in programming — from usernames and passwords to messages,
emails, and even entire books. A **string** is simply a sequence of characters. In this
phase, you'll learn how to create, access, manipulate, and format strings like a pro.

By the end of this phase, you will be able to:

- Create strings using single, double, and triple quotes
- Access individual characters using indexing (positive and negative)
- Extract parts of strings using slicing
- Understand why strings are immutable
- Use essential string methods for real-world text processing
- Format strings beautifully using f-strings and `.format()`
- Work with escape characters for special formatting

---

## Key Concepts

### 1. Creating Strings

Python gives you multiple ways to create strings:

```python
# Single quotes
name = 'Alice'

# Double quotes (exactly the same as single quotes)
greeting = "Hello, World!"

# Triple quotes — for multi-line strings
poem = """Roses are red,
Violets are blue,
Python is awesome,
And so are you!"""

# Triple single quotes work too
note = '''This is a
multi-line note.'''
```

**When to use which?**
- Use single quotes for most strings: `'hello'`
- Use double quotes when your string contains an apostrophe: `"it's great"`
- Use triple quotes for multi-line strings or strings with both types of quotes

### 2. Indexing — Accessing Individual Characters

Each character in a string has a position number called an **index**. Python uses
**zero-based indexing** (counting starts from 0).

```
 String:  P  y  t  h  o  n
 Index:   0  1  2  3  4  5    (positive — left to right)
         -6 -5 -4 -3 -2 -1   (negative — right to left)
```

```python
word = "Python"
print(word[0])    # 'P' — first character
print(word[3])    # 'h' — fourth character
print(word[-1])   # 'n' — last character
print(word[-2])   # 'o' — second to last
```

**Analogy:** Think of a string as a row of lockers. Each locker has a number (index).
Positive numbers count from the left, negative numbers count from the right.

### 3. Slicing — Extracting Substrings

Slicing lets you extract a **portion** of a string using the syntax:
`string[start:stop:step]`

```python
text = "Hello, World!"

# Basic slicing
print(text[0:5])     # 'Hello' — characters at index 0, 1, 2, 3, 4
print(text[7:12])    # 'World'
print(text[:5])      # 'Hello' — from beginning to index 4
print(text[7:])      # 'World!' — from index 7 to end

# With step
print(text[::2])     # 'Hlo ol!' — every 2nd character
print(text[::-1])    # '!dlroW ,olleH' — reversed string!

# Negative indices in slicing
print(text[-6:-1])   # 'World'
```

**Key slicing rules:**
- `start` is **included**, `stop` is **excluded**
- Omitting `start` means "from the beginning"
- Omitting `stop` means "to the end"
- Omitting `step` means step of 1
- Negative step reverses direction

### 4. String Immutability

Strings in Python are **immutable** — once created, they cannot be changed. You can't
modify individual characters.

```python
name = "Hello"
# name[0] = "J"  # ❌ This will cause a TypeError!

# Instead, create a NEW string:
name = "J" + name[1:]  # ✅ 'Jello'
```

**Analogy:** Think of a string as a printed book. You can't erase a letter and write
a new one on the page. But you can photocopy the book with changes — that's a new book
(new string).

### 5. Common String Methods

Python provides many built-in methods to work with strings. Methods are called using
dot notation: `string.method()`

#### Case Methods
```python
text = "Hello World"
text.upper()        # 'HELLO WORLD'
text.lower()        # 'hello world'
text.title()        # 'Hello World'
text.capitalize()   # 'Hello world' (only first char)
text.swapcase()     # 'hELLO wORLD'
```

#### Search Methods
```python
text = "Hello World, Hello Python"
text.find("Hello")       # 0 — index of first occurrence
text.find("Hello", 5)    # 13 — search starting from index 5
text.find("Java")        # -1 — not found
text.count("Hello")      # 2 — number of occurrences
text.startswith("Hello") # True
text.endswith("Python")  # True
```

#### Modification Methods (return new strings)
```python
text = "  Hello World  "
text.strip()              # 'Hello World' — remove leading/trailing whitespace
text.lstrip()             # 'Hello World  ' — remove leading whitespace only
text.rstrip()             # '  Hello World' — remove trailing whitespace only

"Hello World".replace("World", "Python")  # 'Hello Python'
"apple,banana,cherry".split(",")          # ['apple', 'banana', 'cherry']
", ".join(["apple", "banana", "cherry"])  # 'apple, banana, cherry'
```

#### Checking Methods (return True/False)
```python
"hello123".isalnum()    # True — only letters and numbers
"hello".isalpha()       # True — only letters
"12345".isdigit()       # True — only digits
"hello".islower()       # True — all lowercase
"HELLO".isupper()       # True — all uppercase
"  ".isspace()          # True — only whitespace
```

### 6. String Formatting

#### f-strings (Recommended — Python 3.6+)
```python
name = "Alice"
age = 25
print(f"My name is {name} and I am {age} years old.")

# Expressions inside f-strings
print(f"Next year I'll be {age + 1}.")
print(f"Name in uppercase: {name.upper()}")

# Formatting numbers
price = 49.99
print(f"Price: ${price:.2f}")    # Price: $49.99
print(f"Pi: {3.14159:.3f}")      # Pi: 3.142
print(f"Big number: {1000000:,}")  # Big number: 1,000,000
```

#### .format() Method
```python
# Positional arguments
print("Hello, {}! You are {} years old.".format("Bob", 30))

# Named arguments
print("Hello, {name}! You are {age} years old.".format(name="Bob", age=30))

# Indexed arguments
print("{0} loves {1}, but {1} loves {0}".format("Alice", "Bob"))
```

### 7. Escape Characters

Special characters that start with a backslash (`\`):

| Escape Sequence | Meaning                    |
|-----------------|----------------------------|
| `\n`            | New line                   |
| `\t`            | Tab                        |
| `\\`            | Backslash itself           |
| `\'`            | Single quote               |
| `\"`            | Double quote               |

```python
print("Line 1\nLine 2")      # Prints on two lines
print("Column1\tColumn2")     # Tab-separated
print("She said \"Hi!\"")     # She said "Hi!"
print('It\'s a beautiful day') # It's a beautiful day
print("Path: C:\\Users\\file") # Path: C:\Users\file
```

**Raw strings** — prefix with `r` to ignore escape characters:
```python
print(r"C:\new\folder")  # C:\new\folder (no newline from \n)
```

### 8. String Concatenation and Repetition

```python
# Concatenation — joining strings with +
first = "Hello"
second = "World"
combined = first + " " + second  # 'Hello World'

# Repetition — repeating strings with *
line = "-" * 30  # '------------------------------'
echo = "ha" * 3   # 'hahaha'
```

---

## Common Mistakes to Avoid

1. **Index out of range:** Accessing an index that doesn't exist causes an `IndexError`.
2. **Confusing `find()` and `index()`:** `find()` returns -1 if not found; `index()`
   raises a `ValueError`.
3. **Forgetting strings are immutable:** Methods like `upper()` return a NEW string —
   they don't change the original.
4. **Mixing up `split()` and `join()`:** `split()` takes a string and returns a list;
   `join()` takes a list and returns a string.
5. **Not handling edge cases:** Empty strings, single-character strings, strings with
   only spaces — always consider these.

---

## Practice Tips

1. **Experiment in the Python shell:** Open a Python interpreter and try string methods
   interactively. It's the fastest way to learn.
2. **Read the documentation:** Python's string documentation is excellent. Use
   `help(str)` or `help(str.method_name)` in the interpreter.
3. **Practice slicing with different inputs:** Change start, stop, and step values to
   build intuition for how slicing works.
4. **Master f-strings:** They're the most modern and readable way to format strings.
   Use them everywhere.
5. **Build real tools:** Create programs that process text — name formatters, simple
   encryptions, word counters. Real projects cement your understanding.

---

## Real-World Applications

- **Data cleaning:** Stripping whitespace, fixing capitalization in datasets
- **Web development:** Building URLs, parsing HTML, handling user input
- **File processing:** Reading and manipulating text files
- **Security:** Basic text encryption and validation
- **Natural Language Processing:** Word counting, text analysis, sentiment detection
- **User interfaces:** Formatting output for clean display
