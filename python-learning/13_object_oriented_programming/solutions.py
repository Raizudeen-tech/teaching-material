"""
Phase 13: Object-Oriented Programming — Solutions
====================================================

Complete solutions for all exercises.
Try solving the exercises yourself first before looking here!
"""

import math
import random
import string


# =============================================================================
# EXERCISE 1 SOLUTION: Bank Account Class
# =============================================================================

print("=" * 60)
print("EXERCISE 1: Bank Account")
print("=" * 60)


class BankAccount:
    """A bank account with deposit, withdraw, and transfer capabilities."""

    def __init__(self, owner, initial_balance=0):
        self.owner = owner
        self._balance = initial_balance

    def deposit(self, amount):
        """Add money to the account."""
        if amount <= 0:
            print("❌ Deposit amount must be positive!")
            return
        self._balance += amount
        print(f"Deposited ${amount:.2f}. Balance: ${self._balance:.2f}")

    def withdraw(self, amount):
        """Remove money from the account."""
        if amount <= 0:
            print("❌ Withdrawal amount must be positive!")
            return False
        if amount > self._balance:
            print(f"❌ Insufficient funds! Balance: ${self._balance:.2f}")
            return False
        self._balance -= amount
        print(f"Withdrew ${amount:.2f}. Balance: ${self._balance:.2f}")
        return True

    def get_balance(self):
        """Return the current balance."""
        return self._balance

    def transfer(self, amount, other_account):
        """Transfer money from this account to another account."""
        print(f"Transferring ${amount:.2f} from {self.owner} to {other_account.owner}...")
        if self.withdraw(amount):
            other_account.deposit(amount)
            print(f"✅ Transfer complete!")
        else:
            print("❌ Transfer failed.")

    def __str__(self):
        return f"Account of {self.owner}: ${self._balance:.2f}"


# Test
acc1 = BankAccount("Alice", 1000)
acc2 = BankAccount("Bob", 500)
acc1.deposit(200)
acc1.withdraw(50)
acc1.transfer(300, acc2)
print(acc1)
print(acc2)

print()


# =============================================================================
# EXERCISE 2 SOLUTION: Library Management System
# =============================================================================

print("=" * 60)
print("EXERCISE 2: Library Management System")
print("=" * 60)


class Book:
    """Represents a book in the library."""

    def __init__(self, title, author, isbn, copies=1):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.copies = copies
        self.borrowed_count = 0

    def is_available(self):
        """Check if there are copies available to borrow."""
        return (self.copies - self.borrowed_count) > 0

    def available_copies(self):
        """Return number of available copies."""
        return self.copies - self.borrowed_count

    def borrow(self):
        """Borrow a copy of the book."""
        if self.is_available():
            self.borrowed_count += 1
            return True
        return False

    def return_book(self):
        """Return a borrowed copy."""
        if self.borrowed_count > 0:
            self.borrowed_count -= 1
            return True
        return False

    def __str__(self):
        return f"'{self.title}' by {self.author} (ISBN: {self.isbn})"

    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', '{self.isbn}', {self.copies})"


class Library:
    """Manages a collection of books."""

    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        """Add a book to the library."""
        self.books.append(book)
        print(f"📚 Added: {book}")

    def find_book(self, title):
        """Search for a book by title (case-insensitive)."""
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def borrow_book(self, title):
        """Find and borrow a book by title."""
        book = self.find_book(title)
        if book is None:
            print(f"❌ Book '{title}' not found in the library.")
            return False

        if book.borrow():
            print(f"✅ Borrowed: {book} ({book.available_copies()} copies left)")
            return True
        else:
            print(f"❌ No available copies of {book}")
            return False

    def return_book(self, title):
        """Find and return a book by title."""
        book = self.find_book(title)
        if book is None:
            print(f"❌ Book '{title}' not found in the library.")
            return False

        if book.return_book():
            print(f"✅ Returned: {book} ({book.available_copies()} copies available)")
            return True
        else:
            print(f"❌ No copies of '{title}' are currently borrowed.")
            return False

    def list_available(self):
        """Print all books with available copies."""
        print(f"\n📖 Available books at {self.name}:")
        print("-" * 50)
        available = [b for b in self.books if b.is_available()]
        if not available:
            print("  No books available.")
        for book in available:
            print(f"  {book} — {book.available_copies()} available")
        print()

    def __str__(self):
        return f"{self.name} Library ({len(self.books)} books)"


# Test
lib = Library("City Central")
lib.add_book(Book("Python Crash Course", "Eric Matthes", "978-1593279288", 3))
lib.add_book(Book("Clean Code", "Robert Martin", "978-0132350884", 2))
lib.add_book(Book("The Pragmatic Programmer", "David Thomas", "978-0135957059", 1))
print(lib)
lib.list_available()
lib.borrow_book("Python Crash Course")
lib.borrow_book("python crash course")  # Case-insensitive
lib.list_available()
lib.return_book("Python Crash Course")
lib.list_available()

print()


# =============================================================================
# EXERCISE 3 SOLUTION: Student Management System
# =============================================================================

print("=" * 60)
print("EXERCISE 3: Student Management System")
print("=" * 60)


class Student:
    """Represents a student with grade tracking."""

    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = {}  # {"subject": [grade1, grade2, ...]}

    def add_grade(self, subject, grade):
        """Add a grade for a subject (validates 0-100)."""
        if not (0 <= grade <= 100):
            print(f"❌ Invalid grade: {grade}. Must be between 0 and 100.")
            return

        if subject not in self.grades:
            self.grades[subject] = []
        self.grades[subject].append(grade)
        print(f"Added grade {grade} for {subject}")

    def get_average(self, subject=None):
        """Return average for a subject, or overall average if no subject given."""
        if subject:
            # Average for a specific subject
            if subject not in self.grades or not self.grades[subject]:
                return 0
            grades = self.grades[subject]
            return sum(grades) / len(grades)
        else:
            # Overall average across all subjects
            all_grades = []
            for grade_list in self.grades.values():
                all_grades.extend(grade_list)
            if not all_grades:
                return 0
            return sum(all_grades) / len(all_grades)

    def get_best_subject(self):
        """Return the subject with the highest average."""
        if not self.grades:
            return None

        best_subject = None
        best_average = -1

        for subject in self.grades:
            avg = self.get_average(subject)
            if avg > best_average:
                best_average = avg
                best_subject = subject

        return best_subject

    def _get_letter_grade(self, average):
        """Convert a numeric average to a letter grade."""
        if average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"

    def get_report(self):
        """Print a formatted report card."""
        print(f"\n📋 Report Card for {self.name} (ID: {self.student_id})")
        print("=" * 50)

        if not self.grades:
            print("  No grades recorded.")
            return

        for subject, grades in self.grades.items():
            avg = self.get_average(subject)
            letter = self._get_letter_grade(avg)
            grades_str = ", ".join(str(g) for g in grades)
            print(f"  {subject:15} | Grades: {grades_str:20} | Avg: {avg:5.1f} ({letter})")

        overall = self.get_average()
        overall_letter = self._get_letter_grade(overall)
        print("-" * 50)
        print(f"  {'Overall':15} | {'':27} | Avg: {overall:5.1f} ({overall_letter})")
        best = self.get_best_subject()
        if best:
            print(f"  🌟 Best subject: {best}")
        print()

    def __str__(self):
        return f"{self.name} (ID: {self.student_id})"

    def __repr__(self):
        return f"Student('{self.name}', '{self.student_id}')"


# Test
student = Student("Alice Johnson", "STU001")
student.add_grade("Math", 92)
student.add_grade("Math", 88)
student.add_grade("Math", 95)
student.add_grade("English", 85)
student.add_grade("English", 90)
student.add_grade("Science", 78)
student.add_grade("Science", 82)
student.add_grade("Science", 91)
print(student)
print(f"Math average: {student.get_average('Math'):.1f}")
print(f"Overall average: {student.get_average():.1f}")
print(f"Best subject: {student.get_best_subject()}")
student.get_report()

print()


# =============================================================================
# EXERCISE 4 SOLUTION: Shape Calculator with Inheritance
# =============================================================================

print("=" * 60)
print("EXERCISE 4: Shape Calculator")
print("=" * 60)


class Shape:
    """Base class for all shapes."""

    def __init__(self, name, color="white"):
        self.name = name
        self.color = color

    def area(self):
        """Base implementation — children will override."""
        return 0

    def perimeter(self):
        """Base implementation — children will override."""
        return 0

    def describe(self):
        """Print shape info including area and perimeter."""
        print(f"Shape: {self.name}")
        print(f"  Color: {self.color}")
        print(f"  Area: {self.area():.2f}")
        print(f"  Perimeter: {self.perimeter():.2f}")

    def __str__(self):
        return f"{self.name} ({self.color})"


class Circle(Shape):
    """A circle defined by its radius."""

    def __init__(self, radius, color="white"):
        super().__init__("Circle", color)
        self.radius = radius

    def area(self):
        """Return π * r²."""
        return math.pi * self.radius ** 2

    def perimeter(self):
        """Return 2 * π * r (circumference)."""
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    """A rectangle defined by width and height."""

    def __init__(self, width, height, color="white"):
        name = "Square" if width == height else "Rectangle"
        super().__init__(name, color)
        self.width = width
        self.height = height

    def area(self):
        """Return width * height."""
        return self.width * self.height

    def perimeter(self):
        """Return 2 * (width + height)."""
        return 2 * (self.width + self.height)

    def is_square(self):
        """Return True if width equals height."""
        return self.width == self.height


class Triangle(Shape):
    """A triangle defined by its three side lengths."""

    def __init__(self, a, b, c, color="white"):
        super().__init__("Triangle", color)
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        """Calculate area using Heron's formula."""
        s = (self.a + self.b + self.c) / 2  # Semi-perimeter
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def perimeter(self):
        """Return sum of all sides."""
        return self.a + self.b + self.c


# Test
circle = Circle(5, "red")
rect = Rectangle(10, 5, "blue")
square = Rectangle(7, 7, "green")
triangle = Triangle(3, 4, 5, "yellow")

for shape in [circle, rect, square, triangle]:
    shape.describe()
    print()

print(f"Is rect a square? {rect.is_square()}")
print(f"Is square a square? {square.is_square()}")

print()


# =============================================================================
# EXERCISE 5 SOLUTION: Vehicle Hierarchy
# =============================================================================

print("=" * 60)
print("EXERCISE 5: Vehicle Hierarchy")
print("=" * 60)


class Vehicle:
    """Base class for all vehicles."""

    def __init__(self, make, model, year, fuel_capacity):
        # Public attributes
        self.make = make
        self.model = model
        self.year = year

        # Protected attributes
        self._fuel_capacity = fuel_capacity
        self._fuel_level = fuel_capacity  # Start with a full tank
        self._odometer = 0
        self._fuel_consumption = 0.1  # liters per km (default)

        # Private attribute — VIN
        self.__vin = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))

    def start(self):
        """Print starting message."""
        print(f"🚗 {self} is starting... Vroom!")

    def drive(self, km):
        """Drive a given distance if enough fuel."""
        fuel_needed = km * self._fuel_consumption
        if fuel_needed > self._fuel_level:
            max_distance = self._fuel_level / self._fuel_consumption
            print(f"❌ Not enough fuel! Can only drive {max_distance:.1f} km.")
            return

        self._fuel_level -= fuel_needed
        self._odometer += km
        print(f"🛣️  Drove {km} km. Fuel: {self._fuel_level:.1f}L | Odometer: {self._odometer:.0f} km")

    def refuel(self, liters):
        """Add fuel without exceeding capacity."""
        if liters <= 0:
            print("❌ Must refuel a positive amount!")
            return

        old_level = self._fuel_level
        self._fuel_level = min(self._fuel_capacity, self._fuel_level + liters)
        added = self._fuel_level - old_level
        print(f"⛽ Refueled {added:.1f}L. Fuel: {self._fuel_level:.1f}/{self._fuel_capacity}L")

    def get_fuel_level(self):
        """Return current fuel level."""
        return self._fuel_level

    def get_odometer(self):
        """Return odometer reading."""
        return self._odometer

    def get_info(self):
        """Print vehicle information."""
        print(f"\n📋 Vehicle Info: {self}")
        print(f"   Fuel: {self._fuel_level:.1f}/{self._fuel_capacity}L")
        print(f"   Odometer: {self._odometer:.0f} km")
        print(f"   Consumption: {self._fuel_consumption} L/km")
        print()

    def __str__(self):
        return f"{self.year} {self.make} {self.model}"


class Car(Vehicle):
    """A car with lower fuel consumption than the base vehicle."""

    def __init__(self, make, model, year, fuel_capacity, num_doors=4):
        super().__init__(make, model, year, fuel_capacity)
        self.num_doors = num_doors
        self._fuel_consumption = 0.08  # More efficient than default


class Truck(Vehicle):
    """A truck with higher fuel consumption and cargo capacity."""

    def __init__(self, make, model, year, fuel_capacity, payload_capacity):
        super().__init__(make, model, year, fuel_capacity)
        self.payload_capacity = payload_capacity  # kg
        self._current_load = 0
        self._fuel_consumption = 0.15  # Less efficient

    def load_cargo(self, weight):
        """Load cargo if within capacity."""
        if self._current_load + weight > self.payload_capacity:
            remaining = self.payload_capacity - self._current_load
            print(f"⚠️  Cannot load {weight} kg! Only {remaining:.0f} kg capacity remaining.")
            return False
        self._current_load += weight
        print(f"📦 Loaded {weight} kg. Current load: {self._current_load}/{self.payload_capacity} kg")
        return True

    def get_info(self):
        """Override to include cargo info."""
        super().get_info()
        print(f"   Cargo: {self._current_load}/{self.payload_capacity} kg")


class Motorcycle(Vehicle):
    """A motorcycle with the best fuel efficiency."""

    def __init__(self, make, model, year, fuel_capacity):
        super().__init__(make, model, year, fuel_capacity)
        self._fuel_consumption = 0.04  # Very efficient

    def start(self):
        """Override with motorcycle-specific message."""
        print(f"🏍️  {self} roars to life! VROOOOM!")


# Test
car = Car("Toyota", "Camry", 2024, 50)
truck = Truck("Ford", "F-150", 2023, 80, 1000)
bike = Motorcycle("Honda", "CBR600", 2024, 17)

car.start()
car.drive(100)
car.get_info()

truck.start()
truck.load_cargo(800)
truck.load_cargo(1200)
truck.drive(200)
truck.get_info()

bike.start()
bike.drive(150)
bike.get_info()

print()


# =============================================================================
# BONUS SOLUTION: Inventory System
# =============================================================================

print("=" * 60)
print("BONUS: Inventory System")
print("=" * 60)


class Product:
    """Represents a product in inventory."""

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def restock(self, amount):
        """Add stock."""
        if amount <= 0:
            print(f"❌ Restock amount must be positive!")
            return
        self.quantity += amount
        print(f"📦 Restocked {self.name}: +{amount} (now {self.quantity})")

    def sell(self, amount):
        """Sell stock."""
        if amount <= 0:
            print(f"❌ Sell amount must be positive!")
            return False
        if amount > self.quantity:
            print(f"❌ Insufficient stock for {self.name}! Available: {self.quantity}")
            return False
        self.quantity -= amount
        revenue = amount * self.price
        print(f"💰 Sold {amount}x {self.name} for ${revenue:.2f} (remaining: {self.quantity})")
        return True

    def get_value(self):
        """Return total value of this product's stock."""
        return self.price * self.quantity

    def __str__(self):
        return f"{self.name}: ${self.price:.2f} x {self.quantity} = ${self.get_value():.2f}"

    def __repr__(self):
        return f"Product('{self.name}', {self.price}, {self.quantity})"


class Inventory:
    """Manages a collection of products."""

    def __init__(self):
        self.products = {}  # name -> Product

    def add_product(self, product):
        """Add a product to inventory."""
        if product.name in self.products:
            print(f"⚠️  {product.name} already exists. Use restock instead.")
            return
        self.products[product.name] = product
        print(f"✅ Added: {product}")

    def remove_product(self, name):
        """Remove a product from inventory."""
        if name in self.products:
            product = self.products.pop(name)
            print(f"🗑️  Removed: {product}")
            return product
        print(f"❌ Product '{name}' not found.")
        return None

    def sell_product(self, name, quantity):
        """Sell a quantity of a product."""
        if name not in self.products:
            print(f"❌ Product '{name}' not found.")
            return False
        return self.products[name].sell(quantity)

    def restock_product(self, name, quantity):
        """Restock a product."""
        if name not in self.products:
            print(f"❌ Product '{name}' not found.")
            return
        self.products[name].restock(quantity)

    def get_total_value(self):
        """Return total value of all inventory."""
        return sum(p.get_value() for p in self.products.values())

    def get_low_stock(self, threshold=5):
        """Return list of products with stock at or below the threshold."""
        return [p for p in self.products.values() if p.quantity <= threshold]

    def generate_report(self):
        """Print a formatted inventory report."""
        print("\n📊 INVENTORY REPORT")
        print("=" * 55)
        print(f"{'Product':<20} {'Price':>8} {'Qty':>6} {'Value':>10}")
        print("-" * 55)

        for product in self.products.values():
            print(f"{product.name:<20} ${product.price:>7.2f} {product.quantity:>5} ${product.get_value():>9.2f}")

        print("-" * 55)
        print(f"{'TOTAL':<20} {'':>8} {'':>6} ${self.get_total_value():>9.2f}")

        low_stock = self.get_low_stock()
        if low_stock:
            print(f"\n⚠️  Low stock items ({len(low_stock)}):")
            for p in low_stock:
                print(f"   - {p.name}: {p.quantity} remaining")
        print()


# Test
inv = Inventory()
inv.add_product(Product("Laptop", 999.99, 15))
inv.add_product(Product("Mouse", 29.99, 50))
inv.add_product(Product("Keyboard", 79.99, 3))
inv.add_product(Product("Monitor", 349.99, 8))
inv.add_product(Product("USB Cable", 9.99, 2))

inv.sell_product("Laptop", 5)
inv.sell_product("Mouse", 10)
inv.restock_product("Keyboard", 20)

inv.generate_report()

print()
print("=" * 60)
print("All solutions complete! ✅")
print("=" * 60)
