# Phase 8: Collections (Lists, Tuples, Sets, Dictionaries)

## What You'll Learn

Collections are **containers** that hold multiple values in a single variable. Instead
of creating separate variables for every piece of data, collections let you group
related data together. This phase covers the four main collection types in Python.

By the end of this phase, you will be able to:

- Create and manipulate **Lists** (ordered, mutable sequences)
- Work with **Tuples** (ordered, immutable sequences)
- Use **Sets** for unique values and set operations
- Build and navigate **Dictionaries** (key-value pairs)
- Choose the right collection type for each situation
- Iterate over all collection types effectively

---

## Key Concepts

### Overview: The Four Collection Types

| Feature       | List          | Tuple         | Set            | Dictionary       |
|---------------|---------------|---------------|----------------|------------------|
| Syntax        | `[1, 2, 3]`  | `(1, 2, 3)`  | `{1, 2, 3}`   | `{"a": 1}`       |
| Ordered?      | ✅ Yes        | ✅ Yes        | ❌ No          | ✅ Yes (3.7+)    |
| Mutable?      | ✅ Yes        | ❌ No         | ✅ Yes         | ✅ Yes           |
| Duplicates?   | ✅ Allowed    | ✅ Allowed    | ❌ Not allowed | Keys: ❌, Values: ✅ |
| Indexed?      | ✅ Yes        | ✅ Yes        | ❌ No          | By key           |

---

### 1. Lists

A list is an **ordered, mutable** collection. Think of it as a numbered container where
you can add, remove, and change items freely.

```python
# Creating lists
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]  # Can mix types (but usually don't)
empty = []
```

**Analogy:** A list is like a shopping list on your phone. You can add items, remove
items, rearrange them, and see exactly which item is #1, #2, #3, etc.

#### List Methods

| Method                    | Description                                  | Example                        |
|---------------------------|----------------------------------------------|--------------------------------|
| `append(item)`            | Add item to the end                          | `fruits.append("mango")`      |
| `insert(index, item)`     | Insert at specific position                  | `fruits.insert(0, "grape")`   |
| `remove(item)`            | Remove first occurrence                      | `fruits.remove("banana")`     |
| `pop(index)`              | Remove and return item at index (default: last) | `fruits.pop()` or `fruits.pop(0)` |
| `sort()`                  | Sort in place (ascending)                    | `fruits.sort()`               |
| `sort(reverse=True)`      | Sort in place (descending)                   | `numbers.sort(reverse=True)`  |
| `reverse()`               | Reverse the list in place                    | `fruits.reverse()`            |
| `index(item)`             | Find index of first occurrence               | `fruits.index("cherry")`      |
| `count(item)`             | Count occurrences                            | `fruits.count("apple")`       |
| `extend(list2)`           | Add all items from another list              | `fruits.extend(["kiwi"])`     |
| `copy()`                  | Create a shallow copy                        | `new_list = fruits.copy()`    |
| `clear()`                 | Remove all items                             | `fruits.clear()`              |

#### List Slicing
Works the same as string slicing:
```python
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(numbers[2:5])    # [2, 3, 4]
print(numbers[:3])     # [0, 1, 2]
print(numbers[7:])     # [7, 8, 9]
print(numbers[::2])    # [0, 2, 4, 6, 8]
print(numbers[::-1])   # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
```

#### List Comprehensions (Preview)
A concise way to create lists:
```python
squares = [x**2 for x in range(10)]
# [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

evens = [x for x in range(20) if x % 2 == 0]
# [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]
```

---

### 2. Tuples

A tuple is an **ordered, immutable** collection. Once created, you cannot change it.

```python
# Creating tuples
coordinates = (10, 20)
rgb_color = (255, 128, 0)
single_item = (42,)     # Note the comma — without it, it's just (42) = 42
empty_tuple = ()
```

**Analogy:** A tuple is like a sealed envelope. Once you put items inside and seal it,
you can look at the items but can't add, remove, or change them.

#### When to Use Tuples Instead of Lists?
- When data shouldn't change (coordinates, RGB colors, dates)
- As dictionary keys (lists can't be dictionary keys)
- To return multiple values from a function
- For slightly better performance (tuples are faster than lists)

#### Tuple Unpacking
```python
# Unpacking — assigning tuple values to variables
point = (5, 10)
x, y = point  # x = 5, y = 10

# Swap values using tuple unpacking
a, b = 10, 20
a, b = b, a  # Now a = 20, b = 10

# Extended unpacking with *
first, *rest = [1, 2, 3, 4, 5]
# first = 1, rest = [2, 3, 4, 5]
```

---

### 3. Sets

A set is an **unordered collection of unique values**. It automatically removes
duplicates and supports mathematical set operations.

```python
# Creating sets
colors = {"red", "green", "blue"}
numbers = {1, 2, 3, 4, 5}
empty_set = set()  # NOT {} — that creates an empty dictionary!

# Duplicates are automatically removed
items = {1, 2, 2, 3, 3, 3}
print(items)  # {1, 2, 3}
```

**Analogy:** A set is like a bag of unique marbles. You can add marbles, but if you
try to add one that's already there, nothing changes. You also can't tell which marble
is "first" or "third" — they're just "in the bag."

#### Set Operations

| Operation              | Method                    | Operator | Description                    |
|------------------------|---------------------------|----------|--------------------------------|
| Union                  | `a.union(b)`              | `a \| b` | All items from both sets       |
| Intersection           | `a.intersection(b)`      | `a & b`  | Items in both sets             |
| Difference             | `a.difference(b)`        | `a - b`  | Items in a but not in b        |
| Symmetric Difference   | `a.symmetric_difference(b)` | `a ^ b`  | Items in either, but not both |

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)   # {1, 2, 3, 4, 5, 6}  — Union
print(a & b)   # {3, 4}              — Intersection
print(a - b)   # {1, 2}              — Difference
print(a ^ b)   # {1, 2, 5, 6}        — Symmetric difference
```

#### Set Methods
```python
s = {1, 2, 3}
s.add(4)          # Add a single item
s.remove(2)       # Remove item (raises error if not found)
s.discard(99)     # Remove item (NO error if not found)
s.pop()           # Remove and return an arbitrary item
s.clear()         # Remove all items
```

---

### 4. Dictionaries

A dictionary stores data as **key-value pairs**. Each key is unique and maps to a value.

```python
# Creating dictionaries
person = {
    "name": "Alice",
    "age": 25,
    "city": "New York"
}

# Accessing values
print(person["name"])          # "Alice"
print(person.get("age"))      # 25
print(person.get("phone", "N/A"))  # "N/A" (default if key doesn't exist)
```

**Analogy:** A dictionary is like a real dictionary or a phone book. You look up a
**word (key)** to find its **definition (value)**. You don't look things up by page
number — you look them up by name.

#### Dictionary Operations

```python
student = {"name": "Bob", "age": 20}

# Adding / Updating
student["grade"] = "A"           # Add new key-value pair
student["age"] = 21              # Update existing value
student.update({"city": "LA", "age": 22})  # Update multiple

# Removing
del student["grade"]             # Delete a key-value pair
removed = student.pop("city")    # Remove and return value
student.popitem()                # Remove last inserted pair

# Checking keys
"name" in student                # True — checks if key exists
"phone" in student               # False
```

#### Iterating Over Dictionaries

```python
person = {"name": "Alice", "age": 25, "city": "NYC"}

# Iterate over keys (default)
for key in person:
    print(key)

# Iterate over values
for value in person.values():
    print(value)

# Iterate over both keys and values
for key, value in person.items():
    print(f"{key}: {value}")
```

#### Nested Dictionaries

```python
school = {
    "Alice": {"age": 20, "grade": "A", "courses": ["Math", "Science"]},
    "Bob":   {"age": 22, "grade": "B", "courses": ["English", "Art"]},
}

# Accessing nested data
print(school["Alice"]["grade"])         # "A"
print(school["Bob"]["courses"][0])      # "English"
```

---

## Common Mistakes to Avoid

1. **Confusing `{}` for empty set:** Use `set()` for empty sets, not `{}` (that's a dict).
2. **Modifying a list while iterating:** Create a copy or new list instead.
3. **Using mutable types as dict keys:** Lists can't be keys; use tuples instead.
4. **KeyError with dicts:** Use `.get()` to safely access keys that might not exist.
5. **Forgetting that sets are unordered:** Don't rely on the order of elements in a set.
6. **Forgetting the comma in single-item tuples:** `(42)` is just `42`, use `(42,)`.

---

## Practice Tips

1. **Start with lists:** They're the most common and versatile collection.
2. **Think about your data:** Before coding, ask: "Do I need order? Uniqueness? Key-value
   pairs?" The answer determines which collection to use.
3. **Practice converting between types:** `list()`, `tuple()`, `set()`, `dict()` — know
   how to convert one collection to another.
4. **Use print statements:** When working with collections, print them often to see their
   current state.
5. **Build mini-projects:** Contact books, inventories, grade trackers — real projects
   help cement these concepts.
6. **Draw diagrams:** Visualize your data structures on paper before coding them.

---

## Real-World Applications

- **Lists:** Shopping carts, playlists, student rosters, to-do items
- **Tuples:** Coordinates, RGB colors, database records, function return values
- **Sets:** Removing duplicates, finding common friends, tag systems, permissions
- **Dictionaries:** User profiles, configuration settings, JSON data, caching, databases
