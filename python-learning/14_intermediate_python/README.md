# Phase 14: Intermediate Python

---

## What You'll Learn

This phase introduces powerful Pythonic tools that let you write more concise, readable, and expressive code. These features are what separate a beginner from an intermediate Python developer.

By the end of this phase, you will be able to:

- Transform data with list and dictionary comprehensions
- Use lambda functions for short, anonymous operations
- Apply `map()`, `filter()`, and `reduce()` for functional-style data processing
- Enumerate items with `enumerate()` and combine sequences with `zip()`
- Write flexible functions with `*args` and `**kwargs`
- Create simple decorators to extend function behavior
- Understand generators and the `yield` keyword for memory-efficient iteration

---

## Key Concepts

### 1. List Comprehensions

A **list comprehension** creates a new list by transforming and/or filtering elements from an existing iterable — all in a single, readable line.

**Syntax:** `[expression for item in iterable if condition]`

**Analogy:** Think of a list comprehension as an assembly line. Items enter (`for item in iterable`), some get rejected by quality control (`if condition`), and the rest get transformed (`expression`) into finished products.

```python
# Traditional approach
squares = []
for x in range(10):
    squares.append(x ** 2)

# List comprehension — same result, one clean line
squares = [x ** 2 for x in range(10)]

# With filtering
even_squares = [x ** 2 for x in range(10) if x % 2 == 0]
```

**When to use:** When you're building a list by transforming or filtering elements.  
**When NOT to use:** When the logic is complex (more than ~2 conditions or nested operations). Use a regular loop for readability.

---

### 2. Dictionary Comprehensions

Same concept as list comprehensions, but creates dictionaries.

**Syntax:** `{key_expr: value_expr for item in iterable if condition}`

```python
# Create a dict mapping numbers to their squares
squares_dict = {x: x**2 for x in range(6)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# Invert a dictionary
original = {"a": 1, "b": 2, "c": 3}
inverted = {v: k for k, v in original.items()}
# {1: "a", 2: "b", 3: "c"}
```

---

### 3. Lambda Functions

A **lambda** is a small anonymous function defined in a single line. It can take any number of arguments but can only have one expression.

**Syntax:** `lambda arguments: expression`

**Analogy:** A lambda is a sticky note with one simple instruction. It's not a full recipe card (regular function) — it's just a quick reminder for a simple task.

```python
# Regular function
def double(x):
    return x * 2

# Lambda equivalent
double = lambda x: x * 2

# Lambdas shine when passed to other functions
sorted_words = sorted(words, key=lambda w: len(w))
```

**When to use:** As a throwaway function passed to `sorted()`, `map()`, `filter()`, etc.  
**When NOT to use:** For anything complex. If it needs a name or multiple lines, use a regular function.

---

### 4. map() Function

`map()` applies a function to every item in an iterable and returns a map object (iterator).

**Syntax:** `map(function, iterable)`

```python
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))    # [2, 4, 6, 8, 10]
strings = list(map(str, numbers))                  # ['1', '2', '3', '4', '5']
```

**Note:** In modern Python, list comprehensions are often preferred over `map()` for readability.

---

### 5. filter() Function

`filter()` keeps only items that pass a test (the function returns `True`).

**Syntax:** `filter(function, iterable)`

```python
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = list(filter(lambda x: x % 2 == 0, numbers))  # [2, 4, 6, 8, 10]
```

**Comprehension equivalent:** `evens = [x for x in numbers if x % 2 == 0]`

---

### 6. enumerate()

`enumerate()` adds an index counter to any iterable. It returns tuples of `(index, item)`.

**Syntax:** `enumerate(iterable, start=0)`

```python
fruits = ["apple", "banana", "cherry"]

# Without enumerate (the old way)
for i in range(len(fruits)):
    print(f"{i}: {fruits[i]}")

# With enumerate (the Pythonic way)
for i, fruit in enumerate(fruits):
    print(f"{i}: {fruit}")

# Start counting from 1
for i, fruit in enumerate(fruits, start=1):
    print(f"{i}. {fruit}")
```

**Rule:** If you ever find yourself writing `for i in range(len(something))`, use `enumerate()` instead.

---

### 7. zip()

`zip()` combines multiple iterables element-by-element into tuples. It stops at the shortest iterable.

**Syntax:** `zip(iterable1, iterable2, ...)`

```python
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
cities = ["NYC", "LA", "Chicago"]

# Combine them
for name, age, city in zip(names, ages, cities):
    print(f"{name}, age {age}, from {city}")

# Create a dictionary from two lists
name_age = dict(zip(names, ages))  # {'Alice': 25, 'Bob': 30, 'Charlie': 35}
```

---

### 8. *args and **kwargs

These let you write functions that accept a variable number of arguments.

| Syntax | Name | What it collects |
|--------|------|-----------------|
| `*args` | Positional args | Extra positional arguments → tuple |
| `**kwargs` | Keyword args | Extra keyword arguments → dictionary |

```python
def flexible(*args, **kwargs):
    print(f"Positional: {args}")      # Tuple
    print(f"Keyword: {kwargs}")       # Dictionary

flexible(1, 2, 3, name="Alice", age=25)
# Positional: (1, 2, 3)
# Keyword: {'name': 'Alice', 'age': 25}
```

**When to use:** When you need functions that can handle any number of arguments — like a `print()`-style function or a wrapper/decorator.

---

### 9. Decorators (Basic)

A **decorator** is a function that takes another function, adds some behavior, and returns a new function. It's a way to "wrap" functions with extra functionality.

**Syntax:** Use the `@decorator_name` syntax above a function definition.

**Analogy:** A decorator is like a gift wrapper. The gift (original function) stays the same, but you add a pretty wrapper around it (extra behavior before/after).

```python
import time

def timer(func):
    """A decorator that times how long a function takes."""
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(1)
    return "Done"

slow_function()  # Prints: "slow_function took 1.00xx seconds"
```

**Common real-world decorators:** `@property`, `@staticmethod`, `@classmethod`, `@login_required` (Flask).

---

### 10. Generators (Basic Intro with `yield`)

A **generator** is a function that produces values one at a time using `yield` instead of `return`. It's memory-efficient because it doesn't create the entire sequence in memory at once.

**Analogy:** A regular function is like a book — it gives you all the pages at once. A generator is like a storyteller — it tells you one page at a time, and remembers where it left off.

```python
def countdown(n):
    """A generator that counts down from n."""
    while n > 0:
        yield n     # Produce a value and pause
        n -= 1      # Resume here when next value is requested

for num in countdown(5):
    print(num)  # 5, 4, 3, 2, 1
```

**Key differences from regular functions:**

| Regular Function | Generator |
|-----------------|-----------|
| Uses `return` | Uses `yield` |
| Returns all data at once | Produces one value at a time |
| Stores all results in memory | Memory-efficient (lazy evaluation) |
| Called once | Can be iterated over |

---

## Comparison: Traditional vs Pythonic

| Task | Traditional | Pythonic |
|------|------------|---------|
| Transform a list | `for` loop + `append` | List comprehension |
| Filter a list | `for` loop + `if` + `append` | `filter()` or comprehension with `if` |
| Get index in loop | `range(len(...))` | `enumerate()` |
| Iterate in parallel | Manual indexing | `zip()` |
| Short function | `def func(x): return ...` | `lambda x: ...` |
| Add behavior to function | Modify the function | Use a decorator |

---

## Common Mistakes to Avoid

| Mistake | Problem | Fix |
|---------|---------|-----|
| Overusing comprehensions | Unreadable one-liners | If it's complex, use a regular loop |
| Forgetting `list()` around `map()`/`filter()` | Get a map/filter object instead of a list | Wrap with `list()` or use a comprehension |
| Mutating data inside `map()` | Side effects, confusing code | Use `map()` for transformations only |
| Naming `lambda` functions | Defeats the purpose | If it needs a name, use `def` |
| Using `zip()` with unequal lengths | Silently drops extra elements | Use `itertools.zip_longest()` if needed |
| Modifying `*args` or `**kwargs` | They're read-only (conceptually) | Create new variables if you need to modify |

---

## Practice Tips

1. **Rewrite old code:** Go back to your previous exercises and rewrite them using comprehensions, `enumerate()`, and `zip()`.
2. **Start simple:** Practice comprehensions with simple transformations before adding filters.
3. **Print intermediate results:** When chaining `map()` and `filter()`, convert to a list and print to see what's happening.
4. **Decorators by hand:** Before using `@decorator`, try calling `func = decorator(func)` explicitly to understand the mechanism.
5. **Generators for large data:** Whenever you're processing large files or sequences, consider generators.
6. **Compare approaches:** Write the same logic as a loop, a comprehension, and using `map()/filter()`. See which is most readable.

---

## Next Steps

After mastering these intermediate tools, you'll be ready for Phase 15 (Real Projects) where you'll combine everything you've learned into complete, useful applications.
