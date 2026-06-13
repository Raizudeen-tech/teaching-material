# Phase 10: Error Handling

## What You'll Learn

Errors are a natural part of programming. In this phase, you'll learn how to handle them gracefully instead of letting your program crash. You'll learn:

- How to use `try`, `except`, `else`, and `finally`
- Common exception types and when they occur
- How to raise your own exceptions with `raise`
- How to create custom exception classes
- Best practices for error handling

---

## Key Concepts

### 1. Why Error Handling Matters

Imagine you're building an ATM machine. What happens when someone tries to withdraw more money than they have? Or enters "abc" instead of a number? Without error handling, your program would crash. With error handling, you can show a friendly message and let the user try again.

**Without error handling:**
```python
age = int(input("Enter your age: "))  # User types "hello" → 💥 CRASH!
```

**With error handling:**
```python
try:
    age = int(input("Enter your age: "))
except ValueError:
    print("Please enter a valid number!")  # Graceful recovery ✅
```

### 2. Types of Errors in Python

There are three types of errors:

| Type | When it Happens | Example |
|------|----------------|---------|
| **Syntax Error** | Before running (code is invalid) | `if x == 5` (missing `:`) |
| **Runtime Error** | While running (exception) | `10 / 0` (ZeroDivisionError) |
| **Logic Error** | Code runs but gives wrong result | Using `+` instead of `-` |

Error handling deals with **runtime errors** (exceptions). Syntax errors must be fixed in the code. Logic errors must be found through testing.

### 3. The try/except Block

The basic structure for catching exceptions:

```python
try:
    # Code that MIGHT cause an error
    risky_operation()
except ExceptionType:
    # Code that runs IF the error occurs
    handle_the_error()
```

**Analogy:** Think of `try/except` like a **safety net under a tightrope walker**. The walker (your code) tries to cross (execute). If they fall (an error occurs), the safety net (except block) catches them instead of letting them hit the ground (crash).

### 4. Common Exception Types

| Exception | When it Occurs | Example |
|-----------|---------------|---------|
| `ValueError` | Wrong value type | `int("hello")` |
| `TypeError` | Wrong data type in operation | `"hello" + 5` |
| `ZeroDivisionError` | Dividing by zero | `10 / 0` |
| `FileNotFoundError` | File doesn't exist | `open("missing.txt")` |
| `IndexError` | List index out of range | `[1,2,3][10]` |
| `KeyError` | Dictionary key doesn't exist | `{"a": 1}["b"]` |
| `NameError` | Variable not defined | `print(undefined_var)` |
| `AttributeError` | Object has no such attribute | `"hello".appendd()` |
| `OverflowError` | Number too large | Very large calculations |
| `ImportError` | Module not found | `import nonexistent` |

### 5. Multiple except Blocks

You can handle different exceptions differently:

```python
try:
    x = int(input("Enter a number: "))
    result = 10 / x
except ValueError:
    print("That's not a valid number!")
except ZeroDivisionError:
    print("You can't divide by zero!")
```

### 6. The else Clause

The `else` block runs only if **no exception** occurred in the `try` block:

```python
try:
    number = int(input("Enter a number: "))
except ValueError:
    print("Invalid input!")
else:
    print(f"You entered: {number}")  # Only runs if no error
```

### 7. The finally Clause

The `finally` block **always** runs, whether an exception occurred or not. It's typically used for cleanup operations.

```python
try:
    file = open("data.txt")
    data = file.read()
except FileNotFoundError:
    print("File not found!")
finally:
    print("This always executes — cleanup goes here")
```

### 8. The Full try/except/else/finally Structure

```python
try:
    # Risky code
    result = dangerous_operation()
except SpecificError:
    # Handle specific error
    handle_specific_error()
except AnotherError:
    # Handle another error
    handle_another_error()
except Exception as e:
    # Catch-all for any other exception
    print(f"Unexpected error: {e}")
else:
    # Runs only if NO exception occurred
    use_the_result(result)
finally:
    # ALWAYS runs — cleanup code
    cleanup()
```

### 9. Raising Exceptions with `raise`

You can raise your own exceptions when something goes wrong:

```python
def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative!")
    if age > 150:
        raise ValueError("Age seems unrealistic!")
    return age
```

### 10. Custom Exceptions

You can create your own exception classes for specific error conditions:

```python
class InsufficientFundsError(Exception):
    """Raised when a withdrawal exceeds the account balance."""
    pass

class InvalidAmountError(Exception):
    """Raised when an invalid amount is provided."""
    pass

def withdraw(balance, amount):
    if amount <= 0:
        raise InvalidAmountError("Amount must be positive!")
    if amount > balance:
        raise InsufficientFundsError(
            f"Cannot withdraw ₹{amount}. Balance: ₹{balance}"
        )
    return balance - amount
```

### 11. Catching the Exception Object

Use `as` to capture the exception object and access its message:

```python
try:
    number = int("hello")
except ValueError as e:
    print(f"Error occurred: {e}")
    # Output: Error occurred: invalid literal for int() with base 10: 'hello'
```

---

## Common Patterns

### Pattern 1: Input Validation Loop
```python
while True:
    try:
        age = int(input("Enter your age: "))
        break  # Exit loop if no error
    except ValueError:
        print("Invalid input! Please enter a number.")
```

### Pattern 2: Safe Dictionary Access
```python
# Instead of try/except, you can use .get() for dictionaries
value = my_dict.get("key", "default_value")
```

### Pattern 3: EAFP vs LBYL
Python follows **EAFP** (Easier to Ask Forgiveness than Permission):
```python
# EAFP (Pythonic) — try it and handle failure
try:
    value = my_dict[key]
except KeyError:
    value = default

# LBYL (Less Pythonic) — check before acting
if key in my_dict:
    value = my_dict[key]
else:
    value = default
```

---

## Common Mistakes to Avoid

| Mistake | Why It's Bad | Fix |
|---------|-------------|-----|
| Bare `except:` | Catches ALL exceptions, even system ones | Catch specific exceptions |
| Silencing errors | Hiding bugs makes debugging harder | Log or re-raise |
| Too much in `try` | Hard to know what caused the error | Keep `try` blocks small |
| Using exceptions for flow control | Slow and unclear | Use `if/else` for expected conditions |

```python
# ❌ Bad: bare except catches EVERYTHING
try:
    do_something()
except:
    pass

# ✅ Good: catch specific exception
try:
    do_something()
except ValueError as e:
    print(f"Value error: {e}")
```

---

## Practice Tips

1. **Start with common exceptions**: Focus on `ValueError`, `TypeError`, `ZeroDivisionError` first
2. **Think about what can go wrong**: Before writing `try`, ask "what could fail here?"
3. **Keep try blocks small**: Only wrap the risky code, not your entire program
4. **Always be specific**: Catch the exact exception type you expect
5. **Use `as e`**: Capture the error message for better debugging
6. **Test the error paths**: Intentionally cause errors to verify your handling works
7. **Don't silence errors**: At minimum, log or print the error message
8. **Use finally for cleanup**: Close files, database connections, etc.

---

## Quick Reference

```python
# Basic try/except
try:
    risky_code()
except ValueError:
    handle_error()

# Multiple exceptions
except (ValueError, TypeError):
    handle_error()

# Capture error message
except ValueError as e:
    print(f"Error: {e}")

# else (no error occurred)
else:
    success_code()

# finally (always runs)
finally:
    cleanup_code()

# Raise an exception
raise ValueError("Something went wrong!")

# Custom exception
class MyError(Exception):
    pass
```
