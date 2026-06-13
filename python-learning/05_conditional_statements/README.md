# Phase 5: Conditional Statements

## What You'll Learn

In this phase, you'll learn how to make your programs **think and decide**. Just like
you make decisions every day — "If it's raining, I'll take an umbrella; otherwise, I'll
wear sunglasses" — Python can make decisions too using **conditional statements**.

By the end of this phase, you will be able to:

- Use `if`, `elif`, and `else` to control program flow
- Write nested conditions for complex decision-making
- Use the ternary (conditional) operator for concise expressions
- Combine conditions using logical operators (`and`, `or`, `not`)
- Build programs that respond differently based on user input

---

## Key Concepts

### 1. The `if` Statement

The most basic form of decision-making. The code inside the `if` block runs **only if
the condition is True**.

```python
temperature = 35

if temperature > 30:
    print("It's hot outside!")  # This runs because 35 > 30 is True
```

**Analogy:** Think of `if` as a security guard at a door. The guard checks your ID
(the condition). If your ID is valid (condition is True), you're allowed in (the code
runs). If not, nothing happens — you just walk past the door.

### 2. The `if-else` Statement

When you want to do one thing if a condition is True, and **something else** if it's False.

```python
age = 16

if age >= 18:
    print("You can vote!")
else:
    print("Sorry, you're too young to vote.")
```

**Analogy:** It's like a fork in the road. You MUST go one way or the other — there's
no standing still. If the condition is True, you go left; if False, you go right.

### 3. The `if-elif-else` Statement

When you have **more than two possibilities** to check. `elif` is short for "else if".

```python
score = 75

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Your grade is: {grade}")  # Output: Your grade is: C
```

**Important:** Python checks conditions **from top to bottom**. As soon as one condition
is True, it runs that block and **skips all the rest**. The `else` at the end is a
catch-all — it runs if none of the above conditions were True.

**Analogy:** Think of it as a series of filters. Water (your data) flows through each
filter. The first filter it gets caught in determines the result.

### 4. Nested Conditions

You can put `if` statements **inside** other `if` statements. This is useful when a
decision depends on a previous decision.

```python
has_ticket = True
age = 15

if has_ticket:
    if age >= 18:
        print("Welcome to the movie!")
    else:
        print("You need a guardian for this movie.")
else:
    print("Please buy a ticket first.")
```

**Analogy:** It's like going through airport security. First, they check if you have a
boarding pass. Only THEN do they check your ID and luggage. The second check only
happens if you pass the first one.

> ⚠️ **Warning:** Don't nest too deeply (more than 2-3 levels). Deeply nested code
> becomes hard to read. You can often simplify using `and`/`or` operators.

### 5. The Ternary (Conditional) Operator

A shortcut for simple `if-else` statements, written in a single line.

```python
# Regular if-else
if age >= 18:
    status = "Adult"
else:
    status = "Minor"

# Same thing using ternary operator
status = "Adult" if age >= 18 else "Minor"
```

**Syntax:** `value_if_true if condition else value_if_false`

Use this only for **simple** conditions. For complex logic, stick with regular `if-else`.

### 6. Comparison Operators

These operators are used to create conditions:

| Operator | Meaning                  | Example       | Result  |
|----------|--------------------------|---------------|---------|
| `==`     | Equal to                 | `5 == 5`      | `True`  |
| `!=`     | Not equal to             | `5 != 3`      | `True`  |
| `>`      | Greater than             | `5 > 3`       | `True`  |
| `<`      | Less than                | `3 < 5`       | `True`  |
| `>=`     | Greater than or equal to | `5 >= 5`      | `True`  |
| `<=`     | Less than or equal to    | `3 <= 5`      | `True`  |

### 7. Logical Operators

Combine multiple conditions:

| Operator | Meaning                              | Example                        |
|----------|--------------------------------------|--------------------------------|
| `and`    | Both conditions must be True         | `age > 18 and has_id == True`  |
| `or`     | At least one condition must be True  | `is_vip or has_ticket`         |
| `not`    | Reverses the condition               | `not is_banned`                |

### 8. Truthy and Falsy Values

In Python, some values are considered "falsy" (treated as False in conditions):

- `False`, `0`, `0.0`
- `""` (empty string)
- `[]` (empty list), `()` (empty tuple), `{}` (empty dict)
- `None`

Everything else is "truthy" (treated as True).

```python
name = ""
if name:
    print(f"Hello, {name}!")
else:
    print("Name is empty!")  # This runs because "" is falsy
```

---

## Common Mistakes to Avoid

1. **Using `=` instead of `==`:**
   - `=` is assignment: `x = 5` (sets x to 5)
   - `==` is comparison: `x == 5` (checks if x equals 5)

2. **Forgetting the colon (`:`)** at the end of `if`, `elif`, `else` lines.

3. **Incorrect indentation:** Python uses indentation to define code blocks. Everything
   inside an `if` block must be indented consistently (use 4 spaces).

4. **Using `elif` after `else`:** The `else` must always be the **last** block.

---

## Practice Tips

1. **Start simple:** Write basic `if-else` programs before moving to `elif` and nesting.
2. **Trace through your code:** For each condition, ask yourself: "Is this True or False?"
   and follow the path your program takes.
3. **Test edge cases:** What happens at the boundary? If the condition is `age >= 18`,
   test with `age = 17`, `age = 18`, and `age = 19`.
4. **Draw flowcharts:** Before writing complex conditions, sketch out the decision tree
   on paper. It helps visualize the logic.
5. **Practice with real scenarios:** Think of everyday decisions and translate them into
   Python code. "If my balance is enough and the item is in stock, buy it."

---

## Real-World Applications

- **Login systems:** Check if username and password are correct
- **E-commerce:** Apply discounts based on cart value or membership status
- **Games:** Determine game outcomes based on player choices
- **Weather apps:** Suggest clothing based on temperature and weather conditions
- **ATM machines:** Check balance before allowing withdrawals
