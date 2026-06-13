# Phase 2: Variables and Data Types

Now that you can write and run Python scripts, it's time to learn about **variables** — the fundamental building blocks of every program. Variables let your programs remember and work with information.

---

## 🎯 What You'll Learn

- What variables are and why we need them
- How to create and use variables in Python
- Python's naming rules and conventions for variables
- The basic data types: integers, floats, strings, and booleans
- How to check the type of a value
- How to convert between data types

---

## 📚 Key Concepts

### 1. What is a Variable?

A **variable** is a named container that stores a value in the computer's memory.

> 💡 **Analogy:** Think of a variable as a **labeled box**. The label is the variable name, and the content inside is the value. You can put something in the box, look at what's inside, replace the contents, or use the contents in calculations.

```python
name = "Alice"     # A box labeled 'name' containing "Alice"
age = 25           # A box labeled 'age' containing 25
```

**Why do we need variables?**
- To **store** data for later use
- To **reuse** the same value multiple times without retyping it
- To make code **readable** (a name like `total_price` is clearer than just a number)
- To make code **flexible** (change the value in one place, and it updates everywhere)

### 2. Creating Variables in Python

In Python, you create a variable using the **assignment operator** (`=`):

```python
variable_name = value
```

```python
# Creating variables
name = "Alice"
age = 25
height = 5.6
is_student = True
```

**Key points:**
- Python figures out the type automatically — you don't need to declare it
- The `=` sign means "assign the value on the right to the variable on the left"
- It does NOT mean "equals" in the mathematical sense

### 3. Variable Naming Rules and Conventions

#### Rules (you MUST follow these, or Python will give an error):

| Rule | Valid ✅ | Invalid ❌ |
|------|---------|-----------|
| Must start with a letter or underscore | `name`, `_count` | `2name`, `@value` |
| Can contain letters, numbers, underscores | `my_var2`, `score_1` | `my-var`, `my var` |
| Cannot be a Python keyword | `my_class` | `class`, `if`, `for` |
| Case-sensitive | `Name` ≠ `name` ≠ `NAME` | — |

#### Conventions (you SHOULD follow these for clean code):

| Convention | Example | Description |
|-----------|---------|-------------|
| snake_case | `first_name`, `total_price` | ✅ Recommended for variables in Python |
| Descriptive names | `student_age` instead of `x` | ✅ Makes code readable |
| ALL_CAPS | `MAX_SIZE`, `PI` | Used for constants (values that don't change) |
| camelCase | `firstName` | ❌ Not the Python convention (used in JavaScript) |

#### Common Python Keywords (reserved — cannot be used as variable names):
```
False   True    None    and     or      not     if      else
elif    for     while   break   continue return  def     class
import  from    as      try     except  finally raise   with
pass    lambda  yield   global  nonlocal del     in      is
assert
```

### 4. Data Types

Every value in Python has a **type**. The type tells Python what kind of data it is and what operations can be performed on it.

#### 4.1 Integers (`int`)

**Whole numbers** without a decimal point — positive, negative, or zero.

```python
age = 25
temperature = -5
score = 0
population = 7900000000    # Python handles very large numbers easily!
```

**What you can do with integers:**
- Math: `+`, `-`, `*`, `/`, `**` (power), `//` (floor division), `%` (remainder)
- Compare: `==`, `!=`, `>`, `<`, `>=`, `<=`

#### 4.2 Floating-Point Numbers (`float`)

**Decimal numbers** — numbers with a decimal point.

```python
height = 5.9
pi = 3.14159
temperature = -2.5
price = 9.99
```

> ⚠️ **Important:** Floating-point numbers can sometimes have tiny precision errors:
> ```python
> print(0.1 + 0.2)    # Output: 0.30000000000000004 (not exactly 0.3!)
> ```
> This is normal and happens in almost every programming language. For most purposes, it doesn't matter.

#### 4.3 Strings (`str`)

**Text data** — any sequence of characters enclosed in quotes.

```python
name = "Alice"               # Double quotes
greeting = 'Hello!'          # Single quotes (same thing)
address = "123 Main Street"
empty = ""                   # An empty string (no characters)
```

**Useful string operations:**
```python
# Concatenation (joining strings)
full_name = "Alice" + " " + "Johnson"     # "Alice Johnson"

# Repetition
line = "-" * 20                            # "--------------------"

# Length
length = len("Hello")                      # 5
```

#### 4.4 Booleans (`bool`)

**True or False values** — used for logic and decision-making.

```python
is_student = True
is_raining = False
has_passed = True
```

**Key points:**
- Only two possible values: `True` and `False` (note the capital T and F!)
- Used in conditions and comparisons
- `True` behaves like `1` and `False` behaves like `0` in math

```python
print(True + True)     # Output: 2
print(True * 5)        # Output: 5
print(False + 10)      # Output: 10
```

### 5. Checking Data Types

Use the `type()` function to find out what type a value or variable is:

```python
name = "Alice"
age = 25
height = 5.9
is_student = True

print(type(name))        # <class 'str'>
print(type(age))         # <class 'int'>
print(type(height))      # <class 'float'>
print(type(is_student))  # <class 'bool'>
```

### 6. Type Conversion (Casting)

You can convert values from one type to another:

```python
# String to Integer
num_str = "42"
num_int = int(num_str)       # 42 (now an integer)

# Integer to Float
x = 5
x_float = float(x)          # 5.0

# Number to String
age = 25
age_str = str(age)           # "25" (now a string)

# String to Float
price = "9.99"
price_float = float(price)  # 9.99
```

> ⚠️ **Be careful:** Not all conversions are valid!
> ```python
> int("hello")    # ERROR! "hello" is not a number
> int("3.14")     # ERROR! "3.14" has a decimal (use float() first)
> ```

### 7. Multiple Assignment

Python allows some handy shortcuts:

```python
# Assign the same value to multiple variables
x = y = z = 0

# Assign different values in one line
name, age, city = "Alice", 25, "New York"

# Swap two variables (Python makes this easy!)
a = 10
b = 20
a, b = b, a    # Now a=20, b=10
```

### 8. Reassigning Variables

Variables can be changed (reassigned) at any time:

```python
score = 0        # Start with 0
print(score)     # Output: 0

score = 10       # Change to 10
print(score)     # Output: 10

score = score + 5  # Add 5 to current value
print(score)       # Output: 15
```

A variable's type can even change (though this is generally not recommended):

```python
x = 42           # x is an int
x = "hello"      # Now x is a string — Python allows this!
```

---

## 🧠 Quick Reference

| Data Type | Python Type | Example Values | Created With |
|-----------|------------|----------------|-------------|
| Integer | `int` | `0`, `42`, `-7`, `1000000` | Just write a whole number |
| Float | `float` | `3.14`, `-0.5`, `2.0` | Include a decimal point |
| String | `str` | `"hello"`, `'world'`, `""` | Wrap in quotes |
| Boolean | `bool` | `True`, `False` | Use `True` or `False` |

---

## 💡 Practice Tips

1. **Print your variables** frequently to verify they hold the values you expect.
2. **Use `type()`** whenever you're unsure about a variable's data type.
3. **Choose descriptive names** — `student_name` is much better than `s` or `x`.
4. **Try breaking things** — what happens if you add a string and a number? Try it!
5. **Remember:** `=` is assignment, not equality. `x = 5` means "store 5 in x."
6. **Don't use Python keywords** as variable names. If VS Code highlights your variable name in a special color, it might be a keyword!

---

## 📝 What's Next?

After completing this phase, you should be able to:
- ✅ Create variables of different types
- ✅ Follow Python naming conventions
- ✅ Understand and use int, float, str, and bool types
- ✅ Check the type of any variable
- ✅ Convert between data types
- ✅ Swap variable values

Move on to **Phase 3: Input and Output** to learn how to interact with users!
