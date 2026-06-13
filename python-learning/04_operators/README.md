# Phase 4: Operators

Operators are the **verbs** of programming — they perform actions on data. In this phase, you'll learn all the operators Python provides: from basic math to comparisons to logical thinking.

---

## 🎯 What You'll Learn

- Arithmetic operators for math calculations
- Comparison operators for comparing values
- Logical operators for combining conditions
- Assignment operators for shorthand value updates
- Operator precedence (order of operations)

---

## 📚 Key Concepts

### 1. Arithmetic Operators

These operators perform mathematical calculations — the same operations you learned in math class!

| Operator | Name | Example | Result |
|----------|------|---------|--------|
| `+` | Addition | `10 + 3` | `13` |
| `-` | Subtraction | `10 - 3` | `7` |
| `*` | Multiplication | `10 * 3` | `30` |
| `/` | Division | `10 / 3` | `3.333...` |
| `%` | Modulus (Remainder) | `10 % 3` | `1` |
| `**` | Exponentiation (Power) | `2 ** 3` | `8` |
| `//` | Floor Division | `10 // 3` | `3` |

#### Division: `/` vs `//`

```python
print(10 / 3)     # 3.3333333 — Regular division (always returns a float)
print(10 // 3)    # 3         — Floor division (rounds DOWN to nearest integer)
print(-10 // 3)   # -4        — Rounds DOWN, not toward zero!
```

#### Modulus: `%` (Remainder)

The modulus operator gives you the **remainder** after division. This is extremely useful!

```python
print(10 % 3)     # 1   (10 ÷ 3 = 3 remainder 1)
print(15 % 5)     # 0   (15 ÷ 5 = 3 remainder 0)
print(7 % 2)      # 1   (7 ÷ 2 = 3 remainder 1)
```

> 💡 **Common use:** Check if a number is even or odd:
> ```python
> number % 2 == 0    # True if number is even
> number % 2 != 0    # True if number is odd
> ```

#### Exponentiation: `**` (Power)

```python
print(2 ** 3)     # 8    (2 × 2 × 2)
print(5 ** 2)     # 25   (5 × 5)
print(9 ** 0.5)   # 3.0  (square root of 9!)
```

### 2. Comparison Operators

Comparison operators **compare two values** and return a **boolean** (`True` or `False`).

| Operator | Meaning | Example | Result |
|----------|---------|---------|--------|
| `==` | Equal to | `5 == 5` | `True` |
| `!=` | Not equal to | `5 != 3` | `True` |
| `>` | Greater than | `5 > 3` | `True` |
| `<` | Less than | `5 < 3` | `False` |
| `>=` | Greater than or equal to | `5 >= 5` | `True` |
| `<=` | Less than or equal to | `5 <= 3` | `False` |

> ⚠️ **Common mistake:** `=` (assignment) vs `==` (comparison)
> ```python
> x = 5      # This ASSIGNS the value 5 to x
> x == 5     # This CHECKS if x equals 5 (returns True or False)
> ```

```python
age = 18
print(age >= 18)     # True — can vote!
print(age > 21)      # False — not old enough
print(age == 18)     # True — exactly 18
print(age != 20)     # True — not 20
```

#### Comparing Strings:

```python
print("apple" == "apple")     # True
print("Apple" == "apple")     # False — case-sensitive!
print("a" < "b")              # True — alphabetical order
print("banana" > "apple")     # True — 'b' comes after 'a'
```

### 3. Logical Operators

Logical operators combine multiple conditions. Think of them as the words **"and," "or,"** and **"not"** in English.

| Operator | Meaning | Example | Result |
|----------|---------|---------|--------|
| `and` | Both must be True | `True and False` | `False` |
| `or` | At least one must be True | `True or False` | `True` |
| `not` | Reverses True/False | `not True` | `False` |

#### Truth Tables:

**`and` — Both must be True:**
| A | B | A and B |
|---|---|---------|
| True | True | **True** |
| True | False | False |
| False | True | False |
| False | False | False |

**`or` — At least one must be True:**
| A | B | A or B |
|---|---|--------|
| True | True | **True** |
| True | False | **True** |
| False | True | **True** |
| False | False | False |

**`not` — Reverses the value:**
| A | not A |
|---|-------|
| True | False |
| False | True |

#### Practical Examples:

```python
age = 25
has_license = True

# Can this person drive?
can_drive = age >= 18 and has_license    # True (both conditions met)

# Can get a student discount?
is_student = True
is_senior = False
gets_discount = is_student or is_senior   # True (at least one is True)

# Is NOT a minor?
is_minor = age < 18                       # False
is_adult = not is_minor                   # True (reversed!)
```

> 💡 **Analogy:**
> - `and` = You need your keys **AND** your wallet to leave the house
> - `or` = You can pay with cash **OR** card
> - `not` = The light is **NOT** on (so it's off)

### 4. Assignment Operators

Assignment operators are **shortcuts** for updating a variable's value.

| Operator | Example | Equivalent To |
|----------|---------|---------------|
| `=` | `x = 5` | `x = 5` |
| `+=` | `x += 3` | `x = x + 3` |
| `-=` | `x -= 3` | `x = x - 3` |
| `*=` | `x *= 3` | `x = x * 3` |
| `/=` | `x /= 3` | `x = x / 3` |
| `%=` | `x %= 3` | `x = x % 3` |
| `**=` | `x **= 3` | `x = x ** 3` |
| `//=` | `x //= 3` | `x = x // 3` |

```python
score = 100
score += 10      # score is now 110 (added 10)
score -= 5       # score is now 105 (subtracted 5)
score *= 2       # score is now 210 (doubled)
score //= 3      # score is now 70 (floor divided by 3)
```

These shortcuts make code cleaner and are used very frequently in real programs, especially in loops (which you'll learn soon).

### 5. Operator Precedence (Order of Operations)

Just like in math (PEMDAS/BODMAS), Python follows a specific order when evaluating expressions:

| Priority | Operator | Description |
|----------|----------|-------------|
| 1 (highest) | `()` | Parentheses |
| 2 | `**` | Exponentiation |
| 3 | `+x`, `-x`, `not` | Unary plus, minus, NOT |
| 4 | `*`, `/`, `//`, `%` | Multiplication, Division |
| 5 | `+`, `-` | Addition, Subtraction |
| 6 | `==`, `!=`, `>`, `<`, `>=`, `<=` | Comparisons |
| 7 | `and` | Logical AND |
| 8 (lowest) | `or` | Logical OR |

```python
# Without parentheses:
result = 2 + 3 * 4       # 14 (multiplication first: 3*4=12, then 2+12=14)

# With parentheses:
result = (2 + 3) * 4     # 20 (parentheses first: 2+3=5, then 5*4=20)
```

> 💡 **Tip:** When in doubt, use parentheses! They make your code clearer and ensure the correct order.

### 6. Combining Everything

Here's how these operators work together in real scenarios:

```python
# Grade calculator
score = 85
grade_passed = score >= 60                    # True
honor_roll = score >= 90                      # False
needs_improvement = score < 60                # False
good_student = grade_passed and not honor_roll  # True

# Shopping
price = 100
discount_percent = 20
discount_amount = price * discount_percent / 100  # 20.0
final_price = price - discount_amount             # 80.0

# Age check
age = 25
is_teen = age >= 13 and age <= 19             # False
is_adult = age >= 18                          # True
can_rent_car = age >= 21 and has_license      # True
```

---

## 🧠 Quick Reference

| Category | Operators |
|----------|-----------|
| Arithmetic | `+`, `-`, `*`, `/`, `%`, `**`, `//` |
| Comparison | `==`, `!=`, `>`, `<`, `>=`, `<=` |
| Logical | `and`, `or`, `not` |
| Assignment | `=`, `+=`, `-=`, `*=`, `/=`, `%=`, `**=`, `//=` |

---

## 💡 Practice Tips

1. **Practice modulus (`%`)** — it's incredibly useful and often confuses beginners. Try `10 % 2`, `10 % 3`, `10 % 5` to build intuition.
2. **Don't confuse `=` and `==`** — one assigns, the other compares. This is the most common beginner mistake!
3. **Use parentheses** when combining operators to make your intent clear.
4. **Think of `and`/`or`/`not` as English** — "Is the person 18 AND has a license?" translates directly to Python.
5. **Test comparisons in the Python shell** — try different values and predict the output before running.
6. **Build something!** The exercises in this phase combine everything you've learned so far. Take your time with them.

---

## 📝 What's Next?

After completing this phase, you should be able to:
- ✅ Perform all types of arithmetic in Python
- ✅ Compare values and understand the results
- ✅ Combine conditions using `and`, `or`, `not`
- ✅ Use assignment shortcuts (`+=`, `-=`, etc.)
- ✅ Understand operator precedence
- ✅ Build programs that make decisions based on comparisons

Move on to **Phase 5: Conditional Statements** to learn how to make your programs make decisions with `if`, `elif`, and `else`!
