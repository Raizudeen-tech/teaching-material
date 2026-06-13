# Phase 3: Input and Output

Up until now, our programs have used fixed (hardcoded) values. But real programs **interact with users** — they ask questions, accept answers, and respond accordingly. In this phase, you'll learn how to make your programs interactive!

---

## 🎯 What You'll Learn

- How to get input from the user with `input()`
- How to display output with `print()` (advanced techniques)
- How to convert between types with `int()`, `float()`, and `str()`
- How to format strings beautifully using f-strings
- Other string formatting methods

---

## 📚 Key Concepts

### 1. The `input()` Function

The `input()` function **pauses the program** and waits for the user to type something. Whatever they type is returned as a **string**.

```python
name = input("What is your name? ")
print("Hello,", name)
```

When this runs:
```
What is your name? Alice      ← user types "Alice" and presses Enter
Hello, Alice                  ← program responds
```

> 💡 **Key insight:** `input()` **ALWAYS returns a string**, even if the user types a number!
> ```python
> age = input("Enter your age: ")    # User types: 25
> print(type(age))                   # <class 'str'>  ← It's "25", not 25!
> ```

### 2. Type Conversion (Why It Matters Now)

Since `input()` always returns a string, you need to **convert** (cast) the input to the right type if you want to do math with it.

```python
# ❌ This won't work as expected:
age = input("Enter your age: ")      # age is "25" (a string)
# future_age = age + 10              # ERROR! Can't add string + integer

# ✅ Convert to integer first:
age = int(input("Enter your age: "))   # age is now 25 (an integer)
future_age = age + 10                  # Works! 25 + 10 = 35
```

#### Conversion Functions:

| Function | Converts To | Example |
|----------|------------|---------|
| `int()` | Integer | `int("42")` → `42` |
| `float()` | Float | `float("3.14")` → `3.14` |
| `str()` | String | `str(42)` → `"42"` |
| `bool()` | Boolean | `bool(1)` → `True` |

#### Common Pattern — Getting Numbers from Users:

```python
# Getting an integer
age = int(input("Enter your age: "))

# Getting a float (decimal number)
price = float(input("Enter the price: "))

# Getting a string (no conversion needed — input() already returns a string)
name = input("Enter your name: ")
```

> ⚠️ **Warning:** If the user types something that can't be converted, Python will crash with an error:
> ```python
> age = int(input("Enter age: "))    # User types: "hello"
> # ValueError: invalid literal for int() with base 10: 'hello'
> ```
> We'll learn how to handle these errors in a later phase (Error Handling).

### 3. The `print()` Function — Advanced Usage

You already know the basics of `print()`. Let's explore its full power:

#### Printing Multiple Values:
```python
name = "Alice"
age = 25
print("Name:", name, "Age:", age)
# Output: Name: Alice Age: 25
```

#### The `sep` Parameter (Separator):
By default, `print()` adds a **space** between items. You can change this:

```python
print("2025", "06", "13", sep="-")      # Output: 2025-06-13
print("Alice", "Bob", "Charlie", sep=", ")  # Output: Alice, Bob, Charlie
print("A", "B", "C", sep="")            # Output: ABC (no separator)
```

#### The `end` Parameter (Line Ending):
By default, `print()` adds a **newline** at the end. You can change this:

```python
print("Hello", end=" ")     # Doesn't go to next line
print("World")              # Output: Hello World (on one line)

print("Loading", end="...")
print("Done!")               # Output: Loading...Done!
```

### 4. String Formatting — f-strings (The Modern Way)

**f-strings** (formatted string literals) are the cleanest way to combine variables and text. Just put `f` before the string and use `{}` to insert variables:

```python
name = "Alice"
age = 25
print(f"My name is {name} and I am {age} years old.")
# Output: My name is Alice and I am 25 years old.
```

#### Why f-strings are great:
```python
price = 49.99
quantity = 3
total = price * quantity

# ❌ Old way — hard to read
print("Total for " + str(quantity) + " items at $" + str(price) + " each: $" + str(total))

# ✅ f-string way — clean and readable!
print(f"Total for {quantity} items at ${price} each: ${total}")
```

#### Doing Math Inside f-strings:
```python
x = 10
y = 3
print(f"{x} + {y} = {x + y}")        # 10 + 3 = 13
print(f"{x} * {y} = {x * y}")        # 10 * 3 = 30
```

#### Formatting Numbers:
```python
pi = 3.14159265358979

# Limit to 2 decimal places
print(f"Pi: {pi:.2f}")           # Output: Pi: 3.14

# Limit to 4 decimal places
print(f"Pi: {pi:.4f}")           # Output: Pi: 3.1416

# Add comma separators for large numbers
population = 7900000000
print(f"Population: {population:,}")   # Output: Population: 7,900,000,000

# Percentage
score = 0.856
print(f"Score: {score:.1%}")     # Output: Score: 85.6%

# Padding / alignment
name = "Alice"
print(f"|{name:<20}|")          # Left-aligned:  |Alice               |
print(f"|{name:>20}|")          # Right-aligned: |               Alice|
print(f"|{name:^20}|")          # Centered:      |       Alice        |
```

### 5. Other String Formatting Methods (For Reference)

#### Method 2: `.format()` (older but still common)
```python
name = "Alice"
age = 25
print("My name is {} and I am {} years old.".format(name, age))
```

#### Method 3: `%` formatting (oldest — you'll see it in old code)
```python
name = "Alice"
age = 25
print("My name is %s and I am %d years old." % (name, age))
```

> 💡 **Recommendation:** Use **f-strings** for new code. They're the most readable and modern approach.

### 6. Putting It All Together — Interactive Programs

Here's the general pattern for an interactive program:

```python
# 1. Greet the user
print("Welcome to the Calculator!")

# 2. Get input from the user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# 3. Process the data (do calculations)
total = num1 + num2

# 4. Display the result
print(f"The sum of {num1} and {num2} is {total}")
```

This pattern — **Input → Process → Output** — is the foundation of most programs!

---

## 🧠 Quick Reference

| Task | Code |
|------|------|
| Get text input | `name = input("Prompt: ")` |
| Get integer input | `num = int(input("Prompt: "))` |
| Get float input | `num = float(input("Prompt: "))` |
| Print with f-string | `print(f"Hello, {name}!")` |
| Format to 2 decimals | `f"{value:.2f}"` |
| Print without newline | `print("text", end="")` |
| Print with custom separator | `print("a", "b", sep="-")` |

---

## 💡 Practice Tips

1. **Always convert input** to the right type before doing math. `input()` gives you a string!
2. **Use f-strings** — they make your code cleaner and easier to read.
3. **Test with different inputs** — try typing numbers, text, and even nothing to see what happens.
4. **Format your output** — use f-string formatting (like `:.2f`) to make numbers look nice.
5. **Build small interactive programs** — even simple ones like a calculator help reinforce these concepts.
6. **Read error messages** — if you get a `ValueError`, it usually means you tried to convert invalid input.

---

## 📝 What's Next?

After completing this phase, you should be able to:
- ✅ Get input from users and store it in variables
- ✅ Convert input strings to integers and floats
- ✅ Use f-strings to create formatted output
- ✅ Build interactive programs that take input, process it, and show results
- ✅ Format numbers with decimal places, commas, and alignment

Move on to **Phase 4: Operators** to learn about all the operations you can perform on data!
