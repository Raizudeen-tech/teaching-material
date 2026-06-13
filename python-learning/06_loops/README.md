# Phase 6: Loops

## What You'll Learn

Loops are one of the most powerful concepts in programming. They allow you to **repeat
actions** without writing the same code over and over. Imagine having to print "Hello"
100 times — without loops, you'd need 100 print statements. With a loop, you need just 2 lines!

By the end of this phase, you will be able to:

- Use `for` loops to iterate over sequences and ranges
- Use `while` loops for condition-based repetition
- Control loop flow with `break` and `continue`
- Use the `range()` function with start, stop, and step
- Write nested loops for complex patterns
- Apply common loop patterns: counting, accumulation, and searching

---

## Key Concepts

### 1. The `for` Loop

A `for` loop iterates over a **sequence** (like a list, string, or range) and executes
a block of code for each item.

```python
# Iterating over a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# Output:
# apple
# banana
# cherry
```

**Analogy:** Think of a `for` loop as a conveyor belt in a factory. Each item on the
belt (the sequence) passes through a station (the code block) one at a time. The worker
at the station does the same task for every item.

### 2. The `range()` Function

`range()` generates a sequence of numbers. It's the most common way to run a loop a
specific number of times.

```python
# range(stop) — generates 0, 1, 2, ..., stop-1
for i in range(5):
    print(i)  # Prints 0, 1, 2, 3, 4

# range(start, stop) — generates start, start+1, ..., stop-1
for i in range(2, 6):
    print(i)  # Prints 2, 3, 4, 5

# range(start, stop, step) — generates with custom step
for i in range(0, 10, 2):
    print(i)  # Prints 0, 2, 4, 6, 8

# Counting backwards
for i in range(5, 0, -1):
    print(i)  # Prints 5, 4, 3, 2, 1
```

**Key points about `range()`:**
- The **stop** value is **never included** (it stops one before)
- Default **start** is 0
- Default **step** is 1
- Step can be negative for counting backwards

### 3. The `while` Loop

A `while` loop keeps running **as long as a condition is True**. It checks the
condition before each iteration.

```python
count = 0
while count < 5:
    print(f"Count: {count}")
    count += 1  # IMPORTANT: Update the variable to avoid infinite loop!

# Output: Count: 0, Count: 1, Count: 2, Count: 3, Count: 4
```

**Analogy:** A `while` loop is like waiting for a bus. You keep standing at the stop
(checking the condition: "Has the bus arrived?") until the bus comes (condition becomes
False). Each time you check, you're running one iteration.

> ⚠️ **Warning — Infinite Loops:** If the condition never becomes False, the loop runs
> forever! Always make sure something inside the loop changes the condition.
>
> ```python
> # DANGER — Infinite loop!
> while True:
>     print("This never stops!")  # Press Ctrl+C to stop
> ```

### 4. `for` vs `while` — When to Use Which?

| Use `for` when...                          | Use `while` when...                        |
|--------------------------------------------|--------------------------------------------|
| You know how many times to loop            | You don't know how many times to loop      |
| You're iterating over a sequence           | You're waiting for a condition to change    |
| Example: "Print each student's name"       | Example: "Keep asking until valid input"    |

### 5. `break` — Exit the Loop Early

`break` immediately **stops the loop** and jumps to the code after the loop.

```python
for i in range(10):
    if i == 5:
        print("Found 5! Stopping.")
        break
    print(i)
# Output: 0, 1, 2, 3, 4, Found 5! Stopping.
```

**Analogy:** `break` is like the emergency exit in a building. When you hit it, you
leave immediately — you don't visit any more rooms.

### 6. `continue` — Skip to the Next Iteration

`continue` **skips the rest of the current iteration** and moves to the next one.

```python
for i in range(6):
    if i == 3:
        continue  # Skip 3
    print(i)
# Output: 0, 1, 2, 4, 5 (notice 3 is missing)
```

**Analogy:** `continue` is like a speed bump. When you hit it, you skip over the
current task and move on to the next one without stopping completely.

### 7. The `else` Clause with Loops

Python has a unique feature: you can add `else` to a loop. The `else` block runs when
the loop completes **without hitting a `break`**.

```python
for i in range(5):
    if i == 10:  # This will never be True
        break
else:
    print("Loop completed without break!")  # This runs

# But if break IS triggered:
for i in range(5):
    if i == 3:
        break
else:
    print("This won't print because break was triggered")
```

### 8. Nested Loops

A loop inside another loop. The inner loop runs **completely** for each iteration of
the outer loop.

```python
for i in range(3):       # Outer loop: runs 3 times
    for j in range(2):   # Inner loop: runs 2 times per outer iteration
        print(f"i={i}, j={j}")

# Total iterations: 3 × 2 = 6
```

**Analogy:** Think of nested loops as a clock. The minute hand (inner loop) completes
a full rotation for every single step of the hour hand (outer loop).

### 9. Common Loop Patterns

#### Pattern 1: Counting
```python
count = 0
for item in ["a", "b", "c", "d"]:
    count += 1
print(f"Total items: {count}")  # 4
```

#### Pattern 2: Accumulation (Summing)
```python
total = 0
for i in range(1, 6):
    total += i
print(f"Sum of 1-5: {total}")  # 15
```

#### Pattern 3: Searching
```python
numbers = [4, 7, 2, 9, 1, 5]
target = 9
for num in numbers:
    if num == target:
        print(f"Found {target}!")
        break
```

#### Pattern 4: Filtering
```python
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = []
for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)
print(f"Even numbers: {even_numbers}")  # [2, 4, 6, 8, 10]
```

### 10. Useful Built-in Functions with Loops

- `enumerate()` — gives you both index and value
- `zip()` — iterates over multiple sequences at once
- `reversed()` — iterates in reverse order

```python
# enumerate
fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# zip
names = ["Alice", "Bob"]
scores = [90, 85]
for name, score in zip(names, scores):
    print(f"{name}: {score}")
```

---

## Common Mistakes to Avoid

1. **Infinite `while` loops:** Forgetting to update the loop variable.
2. **Off-by-one errors with `range()`:** Remember, `range(5)` gives 0-4, not 0-5.
3. **Modifying a list while iterating over it:** This can cause unexpected behavior.
   Create a new list instead.
4. **Forgetting the colon (`:`)** after `for` and `while` lines.
5. **Using `break` when you mean `continue`** (or vice versa).

---

## Practice Tips

1. **Start with `for` loops:** They're simpler and cover most cases.
2. **Trace your loops on paper:** Write down the value of each variable for every
   iteration. This builds your mental model.
3. **Use print statements for debugging:** Add `print(i)` inside your loop to see
   what's happening at each step.
4. **Master `range()`:** Practice with different combinations of start, stop, and step.
5. **Build patterns gradually:** Start with simple number sequences, then move to
   star/character patterns.
6. **Avoid nested loops when possible:** They can be slow for large data. But for
   learning, they're essential to understand.

---

## Real-World Applications

- **Processing data:** Loop through records in a database or file
- **User input validation:** Keep asking until the user gives valid input
- **Game loops:** The main game loop that updates and renders each frame
- **Automation:** Repeat tasks like renaming files, sending emails, etc.
- **Mathematical computations:** Factorials, Fibonacci, prime numbers
- **Web scraping:** Process each item on a webpage
