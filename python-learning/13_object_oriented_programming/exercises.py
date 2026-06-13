"""
Phase 13: Object-Oriented Programming — Exercises
====================================================

Complete each exercise by filling in the code where indicated.
Each exercise builds on OOP concepts from this phase.

Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Challenging

Solutions are NOT provided here — try your best first!
Check solutions.py only after giving each exercise a genuine attempt.
"""


# =============================================================================
# EXERCISE 1: Bank Account Class ⭐⭐
# =============================================================================
"""
Create a BankAccount class with the following features:

Requirements:
- Constructor takes: owner (str), initial_balance (float, default 0)
- Methods:
    - deposit(amount): Add money to the account
        - Only accept positive amounts
        - Print a confirmation with the new balance
    - withdraw(amount): Remove money from the account
        - Only allow if sufficient funds
        - Only accept positive amounts
        - Print a confirmation or error message
    - get_balance(): Return the current balance
    - transfer(amount, other_account): Transfer money to another account
        - Withdraw from self and deposit into other_account
    - __str__(): Return "Account of {owner}: ${balance:.2f}"

Test your class with:
    acc1 = BankAccount("Alice", 1000)
    acc2 = BankAccount("Bob", 500)
    acc1.deposit(200)
    acc1.withdraw(50)
    acc1.transfer(300, acc2)
    print(acc1)
    print(acc2)

Hints:
- Use self._balance to indicate the balance is protected
- The transfer method should reuse deposit() and withdraw()
"""

class BankAccount:
    def __init__(self, owner, initial_balance=0):
        # TODO: Set up attributes
        pass

    def deposit(self, amount):
        # TODO: Add money (only positive amounts)
        pass

    def withdraw(self, amount):
        # TODO: Remove money (check for sufficient funds)
        pass

    def get_balance(self):
        # TODO: Return balance
        pass

    def transfer(self, amount, other_account):
        # TODO: Transfer money from this account to other_account
        pass

    def __str__(self):
        # TODO: Return formatted string
        pass


# Uncomment to test:
# acc1 = BankAccount("Alice", 1000)
# acc2 = BankAccount("Bob", 500)
# acc1.deposit(200)       # Deposited $200.00. Balance: $1200.00
# acc1.withdraw(50)       # Withdrew $50.00. Balance: $1150.00
# acc1.transfer(300, acc2) # Transferred $300.00 to Bob
# print(acc1)             # Account of Alice: $850.00
# print(acc2)             # Account of Bob: $800.00


# =============================================================================
# EXERCISE 2: Library Management System ⭐⭐
# =============================================================================
"""
Create a Book class and a Library class:

Book class:
- Constructor takes: title (str), author (str), isbn (str), copies (int, default 1)
- Attributes: title, author, isbn, copies, borrowed_count (starts at 0)
- Methods:
    - is_available(): Return True if there are copies available
    - borrow(): Decrease available copies by 1 (if available)
    - return_book(): Increase available copies by 1
    - __str__(): Return "'{title}' by {author} (ISBN: {isbn})"

Library class:
- Constructor takes: name (str)
- Attributes: name, books (empty list)
- Methods:
    - add_book(book): Add a Book object to the library
    - find_book(title): Search for a book by title (case-insensitive)
        Return the Book object or None
    - borrow_book(title): Find and borrow a book by title
        Print success or error messages
    - return_book(title): Find and return a book by title
    - list_available(): Print all available books
    - __str__(): Return "{name} Library ({count} books)"

Hints:
- In find_book(), use .lower() for case-insensitive comparison
- In borrow_book(), use find_book() to avoid duplicating search logic
"""

class Book:
    def __init__(self, title, author, isbn, copies=1):
        # TODO: Set up attributes
        pass

    def is_available(self):
        # TODO: Check if copies > borrowed_count
        pass

    def borrow(self):
        # TODO: Borrow a copy (if available)
        pass

    def return_book(self):
        # TODO: Return a copy
        pass

    def __str__(self):
        # TODO: Return formatted string
        pass


class Library:
    def __init__(self, name):
        # TODO: Set up attributes
        pass

    def add_book(self, book):
        # TODO: Add a book to the library
        pass

    def find_book(self, title):
        # TODO: Search for a book by title (case-insensitive)
        pass

    def borrow_book(self, title):
        # TODO: Find and borrow a book
        pass

    def return_book(self, title):
        # TODO: Find and return a book
        pass

    def list_available(self):
        # TODO: Print all available books
        pass

    def __str__(self):
        # TODO: Return formatted string
        pass


# Uncomment to test:
# lib = Library("City Central")
# lib.add_book(Book("Python Crash Course", "Eric Matthes", "978-1593279288", 3))
# lib.add_book(Book("Clean Code", "Robert Martin", "978-0132350884", 2))
# lib.add_book(Book("The Pragmatic Programmer", "David Thomas", "978-0135957059", 1))
# print(lib)
# lib.list_available()
# lib.borrow_book("Python Crash Course")
# lib.borrow_book("python crash course")  # Case-insensitive
# lib.list_available()
# lib.return_book("Python Crash Course")


# =============================================================================
# EXERCISE 3: Student Management System ⭐⭐
# =============================================================================
"""
Create a Student class with grade tracking:

Student class:
- Constructor takes: name (str), student_id (str)
- Attributes: name, student_id, grades (empty dict: {"subject": [grades]})
- Methods:
    - add_grade(subject, grade): Add a grade (0-100) for a subject
        - Validate that grade is between 0 and 100
        - If subject doesn't exist yet, create it
    - get_average(subject=None):
        - If subject is given, return average for that subject
        - If no subject, return overall average across all subjects
        - Return 0 if no grades exist
    - get_best_subject(): Return the subject with highest average
    - get_report(): Print a formatted report card
    - __str__(): Return "{name} (ID: {student_id})"
    - __repr__(): Return "Student('{name}', '{student_id}')"

Hints:
- Use a dictionary where keys are subjects and values are lists of grades
- For overall average, you can flatten all grade lists into one
- get_best_subject() can use get_average() for each subject
"""

class Student:
    def __init__(self, name, student_id):
        # TODO: Set up attributes
        pass

    def add_grade(self, subject, grade):
        # TODO: Add a grade for a subject (validate 0-100)
        pass

    def get_average(self, subject=None):
        # TODO: Return average for a subject or overall
        pass

    def get_best_subject(self):
        # TODO: Return the subject with the highest average
        pass

    def get_report(self):
        # TODO: Print a formatted report card
        pass

    def __str__(self):
        # TODO: Return formatted string
        pass

    def __repr__(self):
        # TODO: Return developer-readable string
        pass


# Uncomment to test:
# student = Student("Alice Johnson", "STU001")
# student.add_grade("Math", 92)
# student.add_grade("Math", 88)
# student.add_grade("Math", 95)
# student.add_grade("English", 85)
# student.add_grade("English", 90)
# student.add_grade("Science", 78)
# student.add_grade("Science", 82)
# student.add_grade("Science", 91)
# print(student)
# print(f"Math average: {student.get_average('Math'):.1f}")
# print(f"Overall average: {student.get_average():.1f}")
# print(f"Best subject: {student.get_best_subject()}")
# student.get_report()


# =============================================================================
# EXERCISE 4: Shape Calculator with Inheritance ⭐⭐⭐
# =============================================================================
"""
Create a shape hierarchy using inheritance:

Shape (base class):
- Constructor takes: name (str), color (str, default "white")
- Methods:
    - area(): Return 0 (child classes will override)
    - perimeter(): Return 0 (child classes will override)
    - describe(): Print shape name, color, area, and perimeter
    - __str__(): Return "{name} ({color})"

Circle (inherits from Shape):
- Constructor takes: radius (float), color (str, default "white")
- Override area(): π * r²
- Override perimeter(): 2 * π * r

Rectangle (inherits from Shape):
- Constructor takes: width (float), height (float), color (str, default "white")
- Override area(): width * height
- Override perimeter(): 2 * (width + height)
- Additional method: is_square(): Return True if width == height

Triangle (inherits from Shape):
- Constructor takes: a (float), b (float), c (float), color (str, default "white")
    (a, b, c are the three side lengths)
- Override area(): Use Heron's formula:
    s = (a + b + c) / 2
    area = sqrt(s * (s - a) * (s - b) * (s - c))
- Override perimeter(): a + b + c

Hints:
- Import math for pi and sqrt
- Use super().__init__() in each child class
- Heron's formula: s = semi-perimeter, area = √(s(s-a)(s-b)(s-c))
"""

import math

class Shape:
    def __init__(self, name, color="white"):
        # TODO: Set up attributes
        pass

    def area(self):
        # TODO: Return 0 (base implementation)
        pass

    def perimeter(self):
        # TODO: Return 0 (base implementation)
        pass

    def describe(self):
        # TODO: Print shape info including area and perimeter
        pass

    def __str__(self):
        # TODO: Return formatted string
        pass


class Circle(Shape):
    def __init__(self, radius, color="white"):
        # TODO: Call super().__init__() and set radius
        pass

    def area(self):
        # TODO: Return π * r²
        pass

    def perimeter(self):
        # TODO: Return 2 * π * r
        pass


class Rectangle(Shape):
    def __init__(self, width, height, color="white"):
        # TODO: Call super().__init__() and set width, height
        pass

    def area(self):
        # TODO: Return width * height
        pass

    def perimeter(self):
        # TODO: Return 2 * (width + height)
        pass

    def is_square(self):
        # TODO: Return True if width equals height
        pass


class Triangle(Shape):
    def __init__(self, a, b, c, color="white"):
        # TODO: Call super().__init__() and set sides
        pass

    def area(self):
        # TODO: Use Heron's formula
        pass

    def perimeter(self):
        # TODO: Return sum of sides
        pass


# Uncomment to test:
# circle = Circle(5, "red")
# rect = Rectangle(10, 5, "blue")
# square = Rectangle(7, 7, "green")
# triangle = Triangle(3, 4, 5, "yellow")
#
# for shape in [circle, rect, square, triangle]:
#     shape.describe()
#     print()
#
# print(f"Is rect a square? {rect.is_square()}")    # False
# print(f"Is square a square? {square.is_square()}")  # True


# =============================================================================
# EXERCISE 5: Vehicle Hierarchy ⭐⭐⭐
# =============================================================================
"""
Create a vehicle hierarchy with encapsulation:

Vehicle (base class):
- Constructor takes: make (str), model (str), year (int), fuel_capacity (float)
- Attributes:
    - Public: make, model, year
    - Protected: _fuel_level (starts at fuel_capacity), _fuel_capacity
    - Protected: _odometer (starts at 0)
    - Private: __vin (generate a random VIN — a simple random 8-char string)
- Methods:
    - start(): Print starting message
    - drive(km): Reduce fuel, increase odometer
        - Fuel consumption: 0.1 liters per km (override in children)
        - Don't drive if not enough fuel
    - refuel(liters): Add fuel (don't exceed capacity)
    - get_fuel_level(): Return fuel level
    - get_odometer(): Return odometer reading
    - get_info(): Print all vehicle info
    - __str__(): Return "{year} {make} {model}"

Car (inherits from Vehicle):
- Constructor adds: num_doors (int, default 4)
- Fuel consumption: 0.08 liters per km

Truck (inherits from Vehicle):
- Constructor adds: payload_capacity (float, in kg)
- Fuel consumption: 0.15 liters per km
- Additional method: load_cargo(weight): Check if within capacity

Motorcycle (inherits from Vehicle):
- Fuel consumption: 0.04 liters per km
- Override start(): Print a motorcycle-specific message

Hints:
- Use super().__init__() in all child classes
- For VIN generation: import random, string; use random.choices()
- Each child class can have a fuel_consumption attribute
- In drive(), check if fuel is sufficient BEFORE driving
"""

import random
import string

class Vehicle:
    def __init__(self, make, model, year, fuel_capacity):
        # TODO: Set up all attributes (public, protected, private)
        pass

    def start(self):
        # TODO: Print starting message
        pass

    def drive(self, km):
        # TODO: Drive if enough fuel, reduce fuel, increase odometer
        pass

    def refuel(self, liters):
        # TODO: Add fuel without exceeding capacity
        pass

    def get_fuel_level(self):
        # TODO: Return fuel level
        pass

    def get_odometer(self):
        # TODO: Return odometer reading
        pass

    def get_info(self):
        # TODO: Print vehicle info
        pass

    def __str__(self):
        # TODO: Return formatted string
        pass


class Car(Vehicle):
    def __init__(self, make, model, year, fuel_capacity, num_doors=4):
        # TODO: Set up Car with fuel consumption of 0.08
        pass


class Truck(Vehicle):
    def __init__(self, make, model, year, fuel_capacity, payload_capacity):
        # TODO: Set up Truck with fuel consumption of 0.15
        pass

    def load_cargo(self, weight):
        # TODO: Check if weight is within payload capacity
        pass


class Motorcycle(Vehicle):
    def __init__(self, make, model, year, fuel_capacity):
        # TODO: Set up Motorcycle with fuel consumption of 0.04
        pass

    def start(self):
        # TODO: Override with motorcycle-specific start message
        pass


# Uncomment to test:
# car = Car("Toyota", "Camry", 2024, 50)
# truck = Truck("Ford", "F-150", 2023, 80, 1000)
# bike = Motorcycle("Honda", "CBR600", 2024, 17)
#
# car.start()
# car.drive(100)
# car.get_info()
#
# truck.start()
# truck.load_cargo(800)
# truck.load_cargo(1200)  # Should warn about exceeding capacity
# truck.drive(200)
# truck.get_info()
#
# bike.start()  # Different message
# bike.drive(150)
# bike.get_info()


# =============================================================================
# BONUS EXERCISE: Inventory System ⭐⭐⭐
# =============================================================================
"""
Design a simple inventory management system:

Product class:
- Attributes: name, price, quantity
- Methods: restock(amount), sell(amount), get_value() [price * quantity]
- __str__ and __repr__

Inventory class:
- Attributes: products (dict mapping name to Product)
- Methods:
    - add_product(product): Add a product
    - remove_product(name): Remove a product
    - sell_product(name, quantity): Sell a quantity of a product
    - restock_product(name, quantity): Restock a product
    - get_total_value(): Sum of all products' values
    - get_low_stock(threshold=5): Return list of products with stock <= threshold
    - generate_report(): Print a formatted inventory report

This exercise combines many OOP concepts. Build it step by step.

Hint: Start with the Product class and test it fully before building Inventory.
"""

# YOUR CODE HERE — Build the Product and Inventory classes


print("\n✅ Complete the exercises above, then check solutions.py!")
