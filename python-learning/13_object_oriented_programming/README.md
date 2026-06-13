# Phase 13: Object-Oriented Programming (OOP)

---

## What You'll Learn

In this phase, you'll learn to think about code in terms of **objects** — things that have both data (attributes) and behavior (methods). Object-Oriented Programming (OOP) is one of the most important paradigms in software development, and Python makes it approachable and intuitive.

By the end of this phase, you will be able to:

- Define your own classes and create objects from them
- Use the `__init__` constructor to initialize objects
- Understand and use `self` to refer to the current object
- Distinguish between class attributes and instance attributes
- Create methods that operate on object data
- Use inheritance to build specialized classes from general ones
- Override methods and call parent methods with `super()`
- Apply basic encapsulation with naming conventions (`_` and `__`)
- Implement `__str__` and `__repr__` for readable object output

---

## Key Concepts

### 1. Classes and Objects

Think of a **class** as a blueprint, and an **object** as a thing built from that blueprint.

**Analogy:** A class is like a cookie cutter — it defines the shape. Each cookie you stamp out is an object (also called an **instance**). Every cookie has the same shape, but you can decorate each one differently (different attributes).

```python
class Dog:
    pass  # An empty class — the simplest blueprint

buddy = Dog()  # buddy is an object (instance) of the Dog class
max = Dog()    # max is another, separate object
```

- `Dog` is the class (blueprint).
- `buddy` and `max` are objects (instances) — independent cookies from the same cutter.

---

### 2. The `__init__` Method (Constructor)

The `__init__` method is a special method that runs automatically when you create a new object. It's used to set up the object's initial state — to give it its starting attributes.

**Analogy:** When a baby is born, certain things are immediately determined: name, weight, date of birth. The `__init__` method is like the birth process — it initializes the object with its starting data.

```python
class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

buddy = Dog("Buddy", "Golden Retriever")
print(buddy.name)   # "Buddy"
print(buddy.breed)  # "Golden Retriever"
```

- `__init__` is called automatically when you write `Dog("Buddy", "Golden Retriever")`
- The parameters you pass are used to set up the object's attributes

---

### 3. The `self` Keyword

`self` is a reference to the **current object** — the specific instance that a method is being called on. Every method in a class must have `self` as its first parameter (though Python passes it automatically).

**Analogy:** Imagine you're in a group and someone says "raise your hand." The word "your" is like `self` — it refers to whichever specific person is performing the action.

```python
class Dog:
    def __init__(self, name):
        self.name = name  # self.name belongs to THIS specific dog

    def introduce(self):
        print(f"I am {self.name}")  # self refers to the specific dog calling this method

buddy = Dog("Buddy")
max = Dog("Max")

buddy.introduce()  # "I am Buddy" — self is buddy
max.introduce()    # "I am Max" — self is max
```

---

### 4. Instance Attributes and Methods

- **Instance attributes** are variables that belong to a specific object. Each object gets its own copy.
- **Instance methods** are functions defined inside a class that operate on a specific object (they use `self`).

```python
class Student:
    def __init__(self, name, grade):
        self.name = name      # Instance attribute
        self.grade = grade    # Instance attribute

    def is_passing(self):     # Instance method
        return self.grade >= 60

    def improve_grade(self, points):  # Instance method with a parameter
        self.grade += points
```

---

### 5. Class Attributes vs Instance Attributes

- **Class attributes** are shared by ALL objects of that class. They're defined directly in the class body, outside any method.
- **Instance attributes** are unique to each object. They're defined inside methods (usually `__init__`) using `self`.

**Analogy:** All humans share the attribute `species = "Homo sapiens"` (class attribute), but each human has their own `name` (instance attribute).

```python
class Dog:
    species = "Canis familiaris"  # Class attribute — same for all dogs

    def __init__(self, name):
        self.name = name  # Instance attribute — different for each dog

buddy = Dog("Buddy")
max = Dog("Max")

print(buddy.species)  # "Canis familiaris" — shared
print(max.species)    # "Canis familiaris" — shared
print(buddy.name)     # "Buddy" — unique to buddy
print(max.name)       # "Max" — unique to max
```

---

### 6. Inheritance (Single Inheritance)

Inheritance lets you create a new class based on an existing class. The new class (child/subclass) inherits all the attributes and methods of the existing class (parent/superclass) and can add or modify its own.

**Analogy:** A child inherits traits from their parents — eye color, hair color — but also develops their own unique traits. In programming, a `GuideDog` inherits from `Dog` but adds specialized behavior.

```python
class Animal:           # Parent class
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} makes a sound")

class Dog(Animal):      # Child class — inherits from Animal
    def fetch(self):
        print(f"{self.name} fetches the ball!")

buddy = Dog("Buddy")
buddy.speak()   # Inherited from Animal: "Buddy makes a sound"
buddy.fetch()   # Defined in Dog: "Buddy fetches the ball!"
```

---

### 7. Method Overriding

When a child class defines a method with the same name as a method in the parent class, the child's version **overrides** (replaces) the parent's version for objects of the child class.

```python
class Animal:
    def speak(self):
        print("Some generic animal sound")

class Dog(Animal):
    def speak(self):          # Overrides Animal's speak()
        print("Woof! Woof!")

class Cat(Animal):
    def speak(self):          # Overrides Animal's speak()
        print("Meow!")

dog = Dog()
cat = Cat()
dog.speak()  # "Woof! Woof!" — Dog's version
cat.speak()  # "Meow!" — Cat's version
```

---

### 8. The `super()` Function

`super()` lets you call a method from the parent class. This is useful when you want to **extend** the parent's behavior rather than completely replacing it.

```python
class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, "Dog")  # Call Animal's __init__
        self.breed = breed             # Add Dog-specific attribute

buddy = Dog("Buddy", "Golden Retriever")
print(buddy.name)     # "Buddy" — set by Animal's __init__
print(buddy.species)  # "Dog" — set by Animal's __init__
print(buddy.breed)    # "Golden Retriever" — set by Dog's __init__
```

---

### 9. Encapsulation Basics (`_` and `__` Prefixes)

Encapsulation is about controlling access to an object's data. Python uses naming conventions (not strict enforcement) to signal how attributes should be accessed.

| Convention | Meaning | Example |
|------------|---------|---------|
| `name` | Public — use freely | `self.name` |
| `_name` | Protected — "internal use, please don't touch" | `self._balance` |
| `__name` | Private — name-mangled to prevent accidental access | `self.__password` |

**Analogy:** Think of a house. The front door is public (anyone can use it). The garage side door is protected (family and close friends know about it). The safe in the bedroom is private (only you should access it).

```python
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner        # Public
        self._balance = balance   # Protected — "please use methods instead"
        self.__pin = 1234         # Private — name-mangled

    def get_balance(self):
        return self._balance

account = BankAccount("Alice", 1000)
print(account.owner)        # Works fine
print(account._balance)     # Works, but considered bad practice
# print(account.__pin)      # AttributeError!
print(account._BankAccount__pin)  # Works — but this is name-mangling, don't do this
```

---

### 10. `__str__` and `__repr__`

These special methods control how your object is displayed as a string.

| Method | Purpose | When it's used |
|--------|---------|----------------|
| `__str__` | Human-readable output | `print(obj)`, `str(obj)` |
| `__repr__` | Developer-readable output (for debugging) | Interactive console, `repr(obj)` |

**Rule of thumb:** `__str__` is for users, `__repr__` is for developers.

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name} ({self.age} years old)"

    def __repr__(self):
        return f"Dog(name='{self.name}', age={self.age})"

buddy = Dog("Buddy", 3)
print(buddy)        # Calls __str__: "Buddy (3 years old)"
print(repr(buddy))  # Calls __repr__: "Dog(name='Buddy', age=3)"
```

---

## Why OOP Matters

1. **Organization:** Group related data and behavior together.
2. **Reusability:** Inheritance lets you avoid duplicating code.
3. **Abstraction:** Hide complex implementation behind simple interfaces.
4. **Maintainability:** Changes to a class automatically affect all its objects.
5. **Real-world modeling:** OOP naturally maps to real-world entities (users, products, orders).

---

## Common Mistakes to Avoid

| Mistake | Problem | Fix |
|---------|---------|-----|
| Forgetting `self` in method definitions | `TypeError` | Always include `self` as the first parameter |
| Forgetting `self.` when accessing attributes | `NameError` or creates a local variable | Use `self.attribute` inside methods |
| Not calling `super().__init__()` | Parent's setup is skipped | Always call `super().__init__()` in child constructors |
| Modifying class attributes through instances | Creates an instance attribute that shadows the class one | Use `ClassName.attribute` to modify class attributes |
| Overcomplicating with OOP | Not everything needs to be a class | Use OOP when it genuinely helps organize code |

---

## Practice Tips

1. **Start small:** Create simple classes with 1-2 attributes and 1-2 methods. Get comfortable before adding complexity.
2. **Think in objects:** When designing, ask "What are the nouns?" (classes) and "What are the verbs?" (methods).
3. **Draw it out:** Sketch class diagrams showing attributes and methods before coding.
4. **Use `print()` liberally:** Print objects, attributes, and method results to understand what's happening.
5. **Build real things:** The exercises below model real-world systems — banks, libraries, schools. These are the kinds of things OOP was designed for.
6. **Compare with/without OOP:** Try solving a problem without classes first, then with classes. Notice how OOP helps organize the code.
7. **Read others' code:** Look at simple Python projects on GitHub to see how experienced developers use classes.

---

## Terminology Quick Reference

| Term | Definition |
|------|-----------|
| **Class** | A blueprint for creating objects |
| **Object/Instance** | A specific thing created from a class |
| **Attribute** | A variable that belongs to an object or class |
| **Method** | A function defined inside a class |
| **Constructor** | The `__init__` method that initializes objects |
| **Inheritance** | Creating a new class based on an existing one |
| **Parent/Superclass** | The class being inherited from |
| **Child/Subclass** | The class that inherits |
| **Override** | Replacing a parent method in a child class |
| **Encapsulation** | Restricting access to internal data |

---

## Next Steps

After mastering OOP, you'll be ready for Phase 14 (Intermediate Python), where you'll learn powerful Pythonic patterns like list comprehensions, lambda functions, decorators, and generators.
