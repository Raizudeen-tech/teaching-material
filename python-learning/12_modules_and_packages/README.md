# Phase 12: Modules & Packages

## What You'll Learn

As programs grow, you need to organize code into reusable pieces. Modules and packages are Python's way of doing this. In this phase, you'll learn:

- How to import modules using `import`, `from...import`, and `import...as`
- How to create your own modules
- The `__name__ == "__main__"` pattern
- How to use popular built-in modules: `math`, `random`, `datetime`, `os`

---

## Key Concepts

### 1. What is a Module?

A **module** is simply a Python file (`.py`) containing code — functions, variables, classes — that you can use in other programs.

**Analogy:** Think of modules like **toolboxes**. Instead of building every tool yourself, you grab the toolbox you need:
- Need math tools? Grab the `math` toolbox
- Need random numbers? Grab the `random` toolbox
- Need to work with dates? Grab the `datetime` toolbox

**Types of modules:**
- **Built-in modules**: Come pre-installed with Python (`math`, `random`, `os`, `sys`, etc.)
- **Third-party modules**: Installed using `pip` (`requests`, `numpy`, `flask`, etc.)
- **Your own modules**: Python files you create yourself

### 2. The `import` Statement

There are several ways to import modules:

#### Method 1: `import module`
```python
import math
print(math.sqrt(16))    # 4.0
print(math.pi)          # 3.141592653589793
```
You access functions/variables using `module.name`.

#### Method 2: `from module import name`
```python
from math import sqrt, pi
print(sqrt(16))    # 4.0 — no need for math. prefix!
print(pi)          # 3.141592653589793
```
Import specific items directly — no prefix needed.

#### Method 3: `from module import *` (Not Recommended)
```python
from math import *    # Imports EVERYTHING from math
print(sqrt(16))       # Works, but...
```
> ⚠️ **Avoid `import *`** — it clutters your namespace and makes it unclear where functions came from. It can also cause name conflicts.

#### Method 4: `import module as alias`
```python
import datetime as dt
today = dt.date.today()
```
Creates a shorter alias for convenience.

### 3. Creating Your Own Modules

Any Python file is a module! Create a file called `my_helpers.py`:

```python
# my_helpers.py
def greet(name):
    return f"Hello, {name}!"

def add(a, b):
    return a + b

PI = 3.14159
```

Now use it in another file:
```python
# main.py
import my_helpers

print(my_helpers.greet("Alice"))    # Hello, Alice!
print(my_helpers.add(5, 3))        # 8
print(my_helpers.PI)               # 3.14159
```

### 4. `__name__ == "__main__"`

Every Python file has a special variable called `__name__`:
- When you **run the file directly**, `__name__` is set to `"__main__"`
- When the file is **imported as a module**, `__name__` is set to the module's filename

This lets you write code that runs only when the file is executed directly:

```python
# calculator.py
def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

# This block only runs when calculator.py is executed directly
# NOT when it's imported by another file
if __name__ == "__main__":
    print("Testing calculator functions:")
    print(f"add(3, 5) = {add(3, 5)}")
    print(f"multiply(3, 5) = {multiply(3, 5)}")
```

**Why use this?**
- Include test code that runs when you execute the file directly
- Prevent test code from running when the module is imported elsewhere
- It's a Python best practice for all your modules

### 5. Popular Built-in Modules

#### 📐 `math` — Mathematical Functions

| Function/Constant | Description | Example |
|-------------------|-------------|---------|
| `math.sqrt(x)` | Square root | `math.sqrt(16)` → `4.0` |
| `math.ceil(x)` | Round up | `math.ceil(4.2)` → `5` |
| `math.floor(x)` | Round down | `math.floor(4.8)` → `4` |
| `math.pi` | Pi constant | `3.14159...` |
| `math.e` | Euler's number | `2.71828...` |
| `math.factorial(n)` | Factorial | `math.factorial(5)` → `120` |
| `math.pow(x, y)` | Power | `math.pow(2, 3)` → `8.0` |
| `math.log(x)` | Natural log | `math.log(math.e)` → `1.0` |
| `math.gcd(a, b)` | Greatest common divisor | `math.gcd(12, 8)` → `4` |

#### 🎲 `random` — Random Number Generation

| Function | Description | Example |
|----------|-------------|---------|
| `random.randint(a, b)` | Random integer between a and b (inclusive) | `random.randint(1, 6)` → dice roll |
| `random.random()` | Random float between 0 and 1 | `random.random()` → `0.7234...` |
| `random.choice(seq)` | Random item from a sequence | `random.choice(["a","b","c"])` |
| `random.shuffle(list)` | Shuffle a list in-place | Randomizes order |
| `random.sample(seq, k)` | k unique random items | `random.sample(range(100), 5)` |
| `random.uniform(a, b)` | Random float between a and b | `random.uniform(1.0, 10.0)` |

#### 📅 `datetime` — Date and Time

| Class/Method | Description | Example |
|-------------|-------------|---------|
| `date.today()` | Current date | `2024-01-15` |
| `datetime.now()` | Current date and time | `2024-01-15 14:30:00` |
| `timedelta(days=n)` | Duration of time | Add/subtract days |
| `.strftime(format)` | Format date to string | `date.strftime("%d/%m/%Y")` |
| `.strptime(str, fmt)` | Parse string to date | `datetime.strptime("15/01/2024", "%d/%m/%Y")` |

**Common format codes:**
| Code | Meaning | Example |
|------|---------|---------|
| `%Y` | 4-digit year | `2024` |
| `%m` | Month (01-12) | `01` |
| `%d` | Day (01-31) | `15` |
| `%H` | Hour (00-23) | `14` |
| `%M` | Minute (00-59) | `30` |
| `%S` | Second (00-59) | `00` |
| `%A` | Weekday name | `Monday` |
| `%B` | Month name | `January` |

#### 📁 `os` — Operating System Interface

| Function | Description | Example |
|----------|-------------|---------|
| `os.getcwd()` | Current directory | `/home/user` |
| `os.listdir(path)` | List directory contents | `['file1.py', 'file2.txt']` |
| `os.path.exists(path)` | Check if path exists | `True` / `False` |
| `os.path.isfile(path)` | Check if path is a file | `True` / `False` |
| `os.path.isdir(path)` | Check if path is a directory | `True` / `False` |
| `os.path.join(a, b)` | Join path components | `'folder/file.txt'` |
| `os.makedirs(path)` | Create nested directories | Creates all folders |
| `os.path.getsize(path)` | File size in bytes | `1024` |

---

## Packages vs Modules

- A **module** is a single `.py` file
- A **package** is a directory containing multiple modules and a special `__init__.py` file

```
my_package/
├── __init__.py        # Makes it a package (can be empty)
├── helpers.py         # A module
├── calculators.py     # Another module
└── validators.py      # Another module
```

```python
from my_package import helpers
from my_package.calculators import add
```

---

## Common Mistakes to Avoid

| Mistake | Problem | Fix |
|---------|---------|-----|
| `from math import *` | Namespace pollution | Import specific names |
| Naming your file `random.py` | Shadows built-in module | Use unique file names |
| Circular imports | Module A imports B, B imports A | Restructure code |
| Not using `__name__ == "__main__"` | Test code runs on import | Wrap in the guard |

> ⚠️ **Never name your file the same as a built-in module!** If you create `math.py`, Python will import YOUR file instead of the built-in `math` module.

---

## Practice Tips

1. **Explore with `dir()`**: Use `dir(module)` to see everything a module offers
2. **Read docs with `help()`**: Use `help(module.function)` to learn about any function
3. **Start with built-ins**: Master `math`, `random`, `datetime`, and `os` before installing packages
4. **Create helper modules**: Move reusable functions into their own `.py` file
5. **Always use `__name__ == "__main__"`**: Make it a habit for every module you create
6. **Use meaningful aliases**: `import datetime as dt` is fine, but avoid `import datetime as x`
7. **Check before using**: Some functions modify data in-place (like `random.shuffle`), others return new data
8. **Experiment in the REPL**: Open `python3` in terminal and try `import math; dir(math)` to explore

---

## Quick Reference

```python
# Import entire module
import math
math.sqrt(16)

# Import specific items
from math import sqrt, pi
sqrt(16)

# Import with alias
import datetime as dt
dt.date.today()

# Your own module (save as helpers.py)
# helpers.py:
def greet(name):
    return f"Hello, {name}!"

# Use it:
import helpers
helpers.greet("Alice")

# Main guard
if __name__ == "__main__":
    # Only runs when file is executed directly
    test_code()
```
