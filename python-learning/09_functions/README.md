# Phase 9: Functions

## What You'll Learn

Functions are one of the **most important concepts** in programming. In this phase, you'll learn:

- How to define and call functions using `def`
- How parameters and arguments work
- How to return values from functions
- Default parameters and keyword arguments
- Variable scope (local vs global)
- Writing docstrings for documentation
- Returning multiple values from a function

---

## Key Concepts

### 1. What is a Function?

A **function** is a reusable block of code that performs a specific task. Think of it like a **recipe** — you write the recipe once, and you can cook the dish whenever you want without rewriting the steps every time.

**Why use functions?**
- **Reusability**: Write once, use many times
- **Organization**: Break complex problems into smaller, manageable pieces
- **Readability**: Give meaningful names to blocks of code
- **Debugging**: Easier to find and fix bugs in isolated code blocks
- **Collaboration**: Multiple people can work on different functions

### 2. Defining Functions with `def`

```python
def function_name(parameters):
    """Docstring: describes what the function does."""
    # Function body (indented code)
    return result  # optional
```

**Anatomy of a function:**
- `def` — keyword that tells Python "I'm defining a function"
- `function_name` — the name you give the function (follow snake_case convention)
- `parameters` — inputs the function accepts (inside parentheses)
- `:` — colon marks the beginning of the function body
- **Indented block** — the code that runs when the function is called
- `return` — sends a value back to wherever the function was called (optional)

**Analogy:** A function is like a **vending machine**. You put in money (arguments), press a button (call the function), and it gives you a snack (return value). The machine's internal mechanism (function body) is hidden from you.

### 3. Parameters and Arguments

**Parameters** are the variable names listed in the function definition (the placeholders).
**Arguments** are the actual values you pass when calling the function.

```python
def greet(name):       # 'name' is a parameter
    print(f"Hello, {name}!")

greet("Alice")         # "Alice" is an argument
```

**Types of arguments:**

| Type | Description | Example |
|------|-------------|---------|
| Positional | Matched by position | `greet("Alice")` |
| Keyword | Matched by name | `greet(name="Alice")` |
| Default | Has a fallback value | `def greet(name="World")` |

### 4. Return Values

The `return` statement sends a value back from the function to the caller.

```python
def add(a, b):
    return a + b

result = add(3, 5)  # result is 8
```

**Important points about `return`:**
- A function without `return` returns `None` by default
- `return` immediately exits the function — code after it won't run
- You can return any data type: numbers, strings, lists, dictionaries, etc.

### 5. Default Parameters

Default parameters have a pre-assigned value. If the caller doesn't provide an argument for that parameter, the default value is used.

```python
def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

greet("Alice")              # Uses default: "Hello, Alice!"
greet("Alice", "Good day")  # Overrides: "Good day, Alice!"
```

**Rule:** Default parameters must come **after** non-default parameters.

```python
# ✅ Correct
def func(a, b, c=10):
    pass

# ❌ Wrong — SyntaxError
def func(a, b=5, c):
    pass
```

### 6. Keyword Arguments

When calling a function, you can specify arguments by name. This makes the code more readable and allows you to pass arguments in any order.

```python
def create_profile(name, age, city):
    print(f"{name}, {age}, from {city}")

# Using keyword arguments (order doesn't matter)
create_profile(city="Delhi", name="Rahul", age=25)
```

### 7. Variable Scope (Local vs Global)

**Scope** determines where a variable can be accessed.

- **Local variables** — created inside a function, accessible only within that function
- **Global variables** — created outside all functions, accessible everywhere

```python
x = 10          # Global variable

def my_func():
    y = 5       # Local variable
    print(x)    # ✅ Can access global variable
    print(y)    # ✅ Can access local variable

my_func()
print(x)        # ✅ Can access global variable
# print(y)      # ❌ Error! y is local to my_func
```

**The `global` keyword** allows you to modify a global variable inside a function:

```python
counter = 0

def increment():
    global counter
    counter += 1
```

> ⚠️ **Best Practice:** Avoid using `global` excessively. It makes code harder to debug. Instead, pass values as arguments and return results.

### 8. Docstrings

A **docstring** is a string that documents what a function does. It's placed as the first statement inside the function, enclosed in triple quotes.

```python
def calculate_area(length, width):
    """
    Calculate the area of a rectangle.

    Parameters:
        length (float): The length of the rectangle.
        width (float): The width of the rectangle.

    Returns:
        float: The area of the rectangle.
    """
    return length * width
```

You can access a function's docstring using `help(function_name)` or `function_name.__doc__`.

### 9. Multiple Return Values

Python can return multiple values from a function using tuples (you can also use lists or dictionaries).

```python
def get_min_max(numbers):
    return min(numbers), max(numbers)

lowest, highest = get_min_max([3, 1, 7, 2, 9])
print(lowest)    # 1
print(highest)   # 9
```

Behind the scenes, Python packs the values into a tuple and then unpacks them into separate variables.

---

## Common Mistakes to Avoid

| Mistake | Problem | Fix |
|---------|---------|-----|
| Forgetting `return` | Function returns `None` | Add `return` with the value |
| Modifying a mutable default | Shared across calls | Use `None` as default, create inside |
| Wrong argument order | Values go to wrong parameters | Use keyword arguments |
| Using `print` instead of `return` | Can't use the result | Use `return` to send values back |

### The Mutable Default Argument Trap

```python
# ❌ Dangerous — the list is shared across calls!
def add_item(item, items=[]):
    items.append(item)
    return items

# ✅ Safe — create a new list each time
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items
```

---

## Practice Tips

1. **Start small**: Write simple functions first (greet, add two numbers), then gradually increase complexity
2. **One job per function**: Each function should do ONE thing well. If your function is doing too many things, break it into smaller functions
3. **Name clearly**: Function names should describe what they do — `calculate_tax()` is better than `func1()`
4. **Always write docstrings**: Get in the habit of documenting your functions from day one
5. **Test your functions**: Call each function with different inputs to make sure it works correctly
6. **Think about edge cases**: What if someone passes 0? An empty string? A negative number?
7. **Practice refactoring**: Take code you wrote without functions and reorganize it into functions
8. **Trace through your code**: For recursive functions, write out each call on paper to understand the flow

---

## Real-World Analogy

Think of functions like **departments in a company**:
- The **HR department** (function) handles hiring (specific task)
- You send them a resume (argument) and they return a decision (return value)
- Each department has its own internal documents (local variables) that other departments can't see
- The company has shared information (global variables) that everyone can access
- Each department has a description of what they do (docstring)

---

## Quick Reference

```python
# Basic function
def greet(name):
    return f"Hello, {name}!"

# Default parameter
def greet(name="World"):
    return f"Hello, {name}!"

# Multiple parameters
def add(a, b):
    return a + b

# Multiple return values
def divide(a, b):
    return a // b, a % b

# Keyword arguments
result = greet(name="Alice")

# Docstring
def func():
    """This function does something."""
    pass
```
