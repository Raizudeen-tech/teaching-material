# =============================================================================
# Phase 2: Variables and Data Types — Solutions
# =============================================================================
# These are sample solutions. Your answers may differ and still be correct!
# =============================================================================


# -----------------------------------------------------------------------------
# Exercise 1: Personal Information
# -----------------------------------------------------------------------------
name = "Alice"
age = 25
height = 5.6
is_student = True

print("Name:", name)
print("Age:", age)
print("Height:", height, "feet")
print("Student:", is_student)
print()


# -----------------------------------------------------------------------------
# Exercise 2: Age After 10 Years
# -----------------------------------------------------------------------------
current_age = 25
future_age = current_age + 10

print("Current age:", current_age)
print("Age after 10 years:", future_age)
print()


# -----------------------------------------------------------------------------
# Exercise 3: Variable Types
# -----------------------------------------------------------------------------
lucky_number = 7
temperature = 36.6
favorite_color = "blue"
is_happy = True

print("lucky_number:", lucky_number, "— Type:", type(lucky_number))
print("temperature:", temperature, "— Type:", type(temperature))
print("favorite_color:", favorite_color, "— Type:", type(favorite_color))
print("is_happy:", is_happy, "— Type:", type(is_happy))
print()


# -----------------------------------------------------------------------------
# Exercise 4: Swap Two Variables
# -----------------------------------------------------------------------------
a = 50
b = 100

print("Before swap: a =", a, ", b =", b)

# Method 1: Python's elegant swap
a, b = b, a

# Method 2: Using a temporary variable (traditional approach)
# temp = a
# a = b
# b = temp

print("After swap: a =", a, ", b =", b)
print()


# -----------------------------------------------------------------------------
# Exercise 5: String Operations
# -----------------------------------------------------------------------------
first_name = "Alice"
last_name = "Johnson"
full_name = first_name + " " + last_name

print("Full name:", full_name)
print("Length of full name:", len(full_name))
print()


# -----------------------------------------------------------------------------
# Exercise 6: Shopping Cart
# -----------------------------------------------------------------------------
item1_name = "Notebook"
item1_price = 4.99

item2_name = "Pen"
item2_price = 1.50

item3_name = "Eraser"
item3_price = 0.75

total = item1_price + item2_price + item3_price

print("Item 1:", item1_name, "- $" + str(item1_price))
print("Item 2:", item2_name, "- $" + str(item2_price))
print("Item 3:", item3_name, "- $" + str(item3_price))
print("Total: $" + str(total))
print()


# -----------------------------------------------------------------------------
# Exercise 7: Type Conversion
# -----------------------------------------------------------------------------
num_str = "42"
num_int = int(num_str)
num_float = float(num_str)

print("String:", num_str, "— Type:", type(num_str))
print("Integer:", num_int, "— Type:", type(num_int))
print("Float:", num_float, "— Type:", type(num_float))
print(num_int, "+ 8 =", num_int + 8)
print()


# -----------------------------------------------------------------------------
# Exercise 8: Personal Info Card with Variables
# -----------------------------------------------------------------------------
name = "Alice Johnson"
age = 25
city = "New York"
country = "USA"
profession = "Student"
hobby = "Reading"

print("=" * 32)
print("    Name:", name)
print("    Age:", age, "years old")
print("    Location:", city + ",", country)
print("    Profession:", profession)
print("    Hobby:", hobby)
print("=" * 32)
print()


# -----------------------------------------------------------------------------
# Exercise 9: Circle Calculations
# -----------------------------------------------------------------------------
PI = 3.14159
radius = 7
area = PI * radius * radius
circumference = 2 * PI * radius

print("Radius:", radius)
print("Area:", area)
print("Circumference:", circumference)
print()


# -----------------------------------------------------------------------------
# Exercise 10: Variable Reassignment Tracking
# -----------------------------------------------------------------------------
x = 10
print("x =", x, ", type =", type(x))

x = 3.14
print("x =", x, ", type =", type(x))

x = "Hello"
print("x =", x, ", type =", type(x))

x = True
print("x =", x, ", type =", type(x))
