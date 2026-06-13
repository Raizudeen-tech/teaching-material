"""
Phase 13: Object-Oriented Programming — Code Examples
======================================================

This file contains well-commented examples demonstrating every OOP concept
covered in this phase. Run the entire file or copy individual sections
to experiment.
"""


# =============================================================================
# 1. CLASSES AND OBJECTS — The Basics
# =============================================================================

print("=" * 60)
print("1. CLASSES AND OBJECTS")
print("=" * 60)

# A class is defined with the 'class' keyword.
# By convention, class names use CamelCase (capitalize each word).

class Dog:
    """A simple Dog class — our first blueprint."""

    def __init__(self, name, breed, age):
        """
        The constructor — runs automatically when you create a Dog.

        Parameters:
            name (str): The dog's name
            breed (str): The dog's breed
            age (int): The dog's age in years
        """
        # 'self' refers to the specific dog being created.
        # These are INSTANCE ATTRIBUTES — each dog gets its own copy.
        self.name = name
        self.breed = breed
        self.age = age

    def bark(self):
        """Make the dog bark. 'self' lets us access this dog's name."""
        print(f"{self.name} says: Woof! Woof!")

    def describe(self):
        """Print a description of this specific dog."""
        print(f"{self.name} is a {self.age}-year-old {self.breed}.")

    def birthday(self):
        """Celebrate the dog's birthday — increase age by 1."""
        self.age += 1
        print(f"Happy Birthday, {self.name}! You are now {self.age}!")


# Creating objects (instances) from the class
buddy = Dog("Buddy", "Golden Retriever", 3)
max_dog = Dog("Max", "German Shepherd", 5)

# Calling methods on objects
buddy.bark()       # "Buddy says: Woof! Woof!"
max_dog.bark()     # "Max says: Woof! Woof!"

buddy.describe()   # "Buddy is a 3-year-old Golden Retriever."
buddy.birthday()   # "Happy Birthday, Buddy! You are now 4!"

# Accessing attributes directly
print(f"Max's breed: {max_dog.breed}")

# Each object is independent
print(f"Buddy's age: {buddy.age}")  # 4 (after birthday)
print(f"Max's age: {max_dog.age}")  # 5 (unchanged)

print()


# =============================================================================
# 2. CLASS ATTRIBUTES VS INSTANCE ATTRIBUTES
# =============================================================================

print("=" * 60)
print("2. CLASS ATTRIBUTES VS INSTANCE ATTRIBUTES")
print("=" * 60)

class Employee:
    """Demonstrates the difference between class and instance attributes."""

    # CLASS ATTRIBUTES — shared by ALL employees
    company = "TechCorp"
    employee_count = 0

    def __init__(self, name, position, salary):
        # INSTANCE ATTRIBUTES — unique to each employee
        self.name = name
        self.position = position
        self.salary = salary

        # Modify the class attribute (shared counter)
        Employee.employee_count += 1

    def display_info(self):
        print(f"{self.name} | {self.position} | ${self.salary:,} | {self.company}")


# Create employees
alice = Employee("Alice", "Developer", 85000)
bob = Employee("Bob", "Designer", 72000)
charlie = Employee("Charlie", "Manager", 95000)

# Class attribute is shared
print(f"Company: {Employee.company}")          # "TechCorp"
print(f"Total employees: {Employee.employee_count}")  # 3

# All instances can access the class attribute
print(f"Alice's company: {alice.company}")     # "TechCorp"
print(f"Bob's company: {bob.company}")         # "TechCorp"

# Instance attributes are unique
alice.display_info()    # Alice | Developer | $85,000 | TechCorp
bob.display_info()      # Bob | Designer | $72,000 | TechCorp

# Changing a class attribute affects all instances (when accessed via class)
Employee.company = "MegaTech"
print(f"Alice's company: {alice.company}")     # "MegaTech"
print(f"Bob's company: {bob.company}")         # "MegaTech"

print()


# =============================================================================
# 3. MULTIPLE METHODS AND INTERACTION
# =============================================================================

print("=" * 60)
print("3. A MORE COMPLETE CLASS — Rectangle")
print("=" * 60)

class Rectangle:
    """A rectangle with width and height, demonstrating multiple methods."""

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        """Calculate and return the area."""
        return self.width * self.height

    def perimeter(self):
        """Calculate and return the perimeter."""
        return 2 * (self.width + self.height)

    def is_square(self):
        """Check if this rectangle is actually a square."""
        return self.width == self.height

    def scale(self, factor):
        """Scale both dimensions by a factor."""
        self.width *= factor
        self.height *= factor
        print(f"Scaled to {self.width} x {self.height}")

    def describe(self):
        """Print a full description."""
        shape_type = "square" if self.is_square() else "rectangle"
        print(f"This {shape_type} is {self.width} x {self.height}")
        print(f"  Area: {self.area()}")
        print(f"  Perimeter: {self.perimeter()}")


rect = Rectangle(10, 5)
rect.describe()

square = Rectangle(7, 7)
square.describe()

rect.scale(2)
rect.describe()

print()


# =============================================================================
# 4. INHERITANCE
# =============================================================================

print("=" * 60)
print("4. INHERITANCE")
print("=" * 60)

class Animal:
    """Base class (parent) for all animals."""

    def __init__(self, name, species):
        self.name = name
        self.species = species
        self.energy = 100

    def eat(self, food):
        """All animals can eat — restores energy."""
        self.energy = min(100, self.energy + 20)
        print(f"{self.name} eats {food}. Energy: {self.energy}")

    def sleep(self):
        """All animals can sleep — restores energy."""
        self.energy = 100
        print(f"{self.name} sleeps. Energy fully restored!")

    def speak(self):
        """Generic speak — child classes will override this."""
        print(f"{self.name} makes a sound.")


class Dog(Animal):
    """Dog inherits from Animal and adds dog-specific behavior."""

    def __init__(self, name, breed):
        # Call the parent's __init__ to set name, species, energy
        super().__init__(name, "Dog")
        self.breed = breed       # Dog-specific attribute
        self.tricks = []         # Dog-specific attribute

    def speak(self):
        """Override: Dogs bark instead of making a generic sound."""
        self.energy -= 5
        print(f"{self.name} says: Woof! Woof! (Energy: {self.energy})")

    def learn_trick(self, trick):
        """Dog-specific method — animals in general don't learn tricks."""
        self.tricks.append(trick)
        print(f"{self.name} learned: {trick}!")

    def show_tricks(self):
        """Show all tricks this dog knows."""
        if self.tricks:
            print(f"{self.name} knows: {', '.join(self.tricks)}")
        else:
            print(f"{self.name} doesn't know any tricks yet.")


class Cat(Animal):
    """Cat inherits from Animal."""

    def __init__(self, name, is_indoor):
        super().__init__(name, "Cat")
        self.is_indoor = is_indoor

    def speak(self):
        """Override: Cats meow."""
        self.energy -= 3
        print(f"{self.name} says: Meow! (Energy: {self.energy})")

    def purr(self):
        """Cat-specific method."""
        print(f"{self.name} is purring... 😻")


# Create instances
rex = Dog("Rex", "Labrador")
whiskers = Cat("Whiskers", True)

# Inherited methods work
rex.eat("bone")          # Inherited from Animal
whiskers.eat("fish")     # Inherited from Animal

# Overridden methods use the child's version
rex.speak()              # "Rex says: Woof! Woof!"
whiskers.speak()         # "Whiskers says: Meow!"

# Child-specific methods
rex.learn_trick("Sit")
rex.learn_trick("Roll over")
rex.show_tricks()

whiskers.purr()

# isinstance() checks
print(f"\nIs rex a Dog? {isinstance(rex, Dog)}")         # True
print(f"Is rex an Animal? {isinstance(rex, Animal)}")     # True
print(f"Is whiskers a Dog? {isinstance(whiskers, Dog)}")  # False

print()


# =============================================================================
# 5. METHOD OVERRIDING AND super()
# =============================================================================

print("=" * 60)
print("5. METHOD OVERRIDING AND super()")
print("=" * 60)

class Vehicle:
    """Base class for vehicles."""

    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.is_running = False

    def start(self):
        self.is_running = True
        print(f"{self.make} {self.model} started.")

    def stop(self):
        self.is_running = False
        print(f"{self.make} {self.model} stopped.")

    def describe(self):
        status = "running" if self.is_running else "off"
        print(f"{self.year} {self.make} {self.model} — {status}")


class ElectricCar(Vehicle):
    """Electric car extends Vehicle with battery-specific behavior."""

    def __init__(self, make, model, year, battery_capacity):
        # super().__init__() calls Vehicle's __init__ — we DON'T duplicate code
        super().__init__(make, model, year)
        self.battery_capacity = battery_capacity  # kWh
        self.charge_level = 100  # percentage

    def start(self):
        """Override: Check charge before starting."""
        if self.charge_level <= 0:
            print("Battery dead! Cannot start.")
            return
        # Call parent's start method for the common behavior
        super().start()
        print(f"  Battery: {self.charge_level}%")

    def charge(self):
        """Electric car-specific method."""
        self.charge_level = 100
        print(f"{self.make} {self.model} fully charged! ⚡")

    def describe(self):
        """Override: Add battery info to the description."""
        super().describe()  # Call parent's describe first
        print(f"  Battery: {self.battery_capacity} kWh, Charge: {self.charge_level}%")


tesla = ElectricCar("Tesla", "Model 3", 2024, 75)
tesla.start()       # Checks charge, then starts
tesla.describe()    # Shows vehicle info + battery info

tesla.stop()
tesla.charge()

print()


# =============================================================================
# 6. ENCAPSULATION — Public, Protected, Private
# =============================================================================

print("=" * 60)
print("6. ENCAPSULATION")
print("=" * 60)

class BankAccount:
    """Demonstrates encapsulation with different access levels."""

    def __init__(self, owner, initial_balance, pin):
        self.owner = owner              # Public — anyone can see
        self._balance = initial_balance  # Protected — "internal, use methods"
        self.__pin = pin                 # Private — name-mangled

    def deposit(self, amount):
        """Public method to deposit money (the safe way to modify _balance)."""
        if amount > 0:
            self._balance += amount
            print(f"Deposited ${amount:.2f}. New balance: ${self._balance:.2f}")
        else:
            print("Deposit amount must be positive!")

    def withdraw(self, amount, pin):
        """Public method to withdraw money — requires PIN verification."""
        if pin != self.__pin:
            print("❌ Incorrect PIN!")
            return False

        if amount > self._balance:
            print("❌ Insufficient funds!")
            return False

        self._balance -= amount
        print(f"Withdrew ${amount:.2f}. New balance: ${self._balance:.2f}")
        return True

    def get_balance(self):
        """Public getter — the proper way to check the balance."""
        return self._balance

    def _calculate_interest(self):
        """Protected method — meant for internal use by the class or subclasses."""
        return self._balance * 0.05


account = BankAccount("Alice", 1000, 1234)

# Public access — fine
print(f"Owner: {account.owner}")

# Using public methods — the RIGHT way
account.deposit(500)
account.withdraw(200, 1234)  # Correct PIN
account.withdraw(100, 9999)  # Wrong PIN

# Protected access — works but not recommended
print(f"Balance (direct): ${account._balance:.2f}")  # Works, but bad practice
print(f"Balance (method): ${account.get_balance():.2f}")  # Preferred!

# Private access — blocked by name mangling
try:
    print(account.__pin)  # This will fail!
except AttributeError as e:
    print(f"Cannot access __pin: {e}")

# Name-mangled version exists, but DON'T use this!
# print(account._BankAccount__pin)  # This would work but defeats the purpose

print()


# =============================================================================
# 7. __str__ AND __repr__
# =============================================================================

print("=" * 60)
print("7. __str__ AND __repr__")
print("=" * 60)

class Book:
    """Demonstrates __str__ and __repr__ for nice object display."""

    def __init__(self, title, author, pages, price):
        self.title = title
        self.author = author
        self.pages = pages
        self.price = price

    def __str__(self):
        """
        Human-readable string — what users see.
        Called by: print(book), str(book), f"{book}"
        """
        return f"'{self.title}' by {self.author}"

    def __repr__(self):
        """
        Developer-readable string — for debugging.
        Called by: repr(book), in the interactive console
        Should ideally be something you could copy-paste to recreate the object.
        """
        return f"Book('{self.title}', '{self.author}', {self.pages}, {self.price})"


book1 = Book("The Great Gatsby", "F. Scott Fitzgerald", 180, 12.99)
book2 = Book("1984", "George Orwell", 328, 10.99)

# __str__ is called by print()
print(book1)        # 'The Great Gatsby' by F. Scott Fitzgerald

# __repr__ is called by repr()
print(repr(book1))  # Book('The Great Gatsby', 'F. Scott Fitzgerald', 180, 12.99)

# In f-strings, __str__ is used
print(f"I'm reading {book1}")

# In lists, __repr__ is used
books = [book1, book2]
print(f"My books: {books}")

print()


# =============================================================================
# 8. PUTTING IT ALL TOGETHER — A Complete Example
# =============================================================================

print("=" * 60)
print("8. COMPLETE EXAMPLE — Playlist System")
print("=" * 60)

class Song:
    """Represents a single song."""

    def __init__(self, title, artist, duration_seconds):
        self.title = title
        self.artist = artist
        self.duration = duration_seconds  # Duration in seconds

    def formatted_duration(self):
        """Return duration as M:SS format."""
        minutes = self.duration // 60
        seconds = self.duration % 60
        return f"{minutes}:{seconds:02d}"

    def __str__(self):
        return f"{self.title} - {self.artist} ({self.formatted_duration()})"

    def __repr__(self):
        return f"Song('{self.title}', '{self.artist}', {self.duration})"


class Playlist:
    """A playlist containing multiple songs."""

    def __init__(self, name):
        self.name = name
        self._songs = []  # Protected — use methods to manage

    def add_song(self, song):
        """Add a song to the playlist."""
        self._songs.append(song)
        print(f"  Added: {song}")

    def remove_song(self, title):
        """Remove a song by title."""
        for song in self._songs:
            if song.title.lower() == title.lower():
                self._songs.remove(song)
                print(f"  Removed: {song}")
                return True
        print(f"  Song '{title}' not found.")
        return False

    def total_duration(self):
        """Calculate total playlist duration."""
        total = sum(song.duration for song in self._songs)
        minutes = total // 60
        seconds = total % 60
        return f"{minutes}:{seconds:02d}"

    def song_count(self):
        """Return the number of songs."""
        return len(self._songs)

    def display(self):
        """Display the full playlist."""
        print(f"\n🎵 Playlist: {self.name}")
        print(f"   {self.song_count()} songs | Total: {self.total_duration()}")
        print("-" * 45)
        for i, song in enumerate(self._songs, 1):
            print(f"   {i}. {song}")
        print()

    def __str__(self):
        return f"Playlist '{self.name}' ({self.song_count()} songs)"


# Create songs
song1 = Song("Bohemian Rhapsody", "Queen", 355)
song2 = Song("Hotel California", "Eagles", 390)
song3 = Song("Imagine", "John Lennon", 183)
song4 = Song("Stairway to Heaven", "Led Zeppelin", 482)

# Create a playlist and add songs
my_playlist = Playlist("Classic Rock")
my_playlist.add_song(song1)
my_playlist.add_song(song2)
my_playlist.add_song(song3)
my_playlist.add_song(song4)

# Display the playlist
my_playlist.display()

# Remove a song
my_playlist.remove_song("Imagine")
my_playlist.display()

# Print the playlist object
print(my_playlist)

print()
print("=" * 60)
print("End of OOP Examples!")
print("=" * 60)
