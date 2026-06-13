# =============================================================================
# Phase 4: Operators — Solutions
# =============================================================================
# These are sample solutions. Your answers may differ and still be correct!
# =============================================================================


# -----------------------------------------------------------------------------
# Exercise 1: Even or Odd Checker
# -----------------------------------------------------------------------------
number = int(input("Enter a number: "))

is_even = number % 2 == 0
is_odd = number % 2 != 0

print(f"{number} is odd: {is_odd}")
print(f"{number} is even: {is_even}")
print()


# -----------------------------------------------------------------------------
# Exercise 2: Grade Calculator
# -----------------------------------------------------------------------------
score = int(input("Enter your score (0-100): "))

is_A = score >= 90
is_B = score >= 80 and score < 90
is_C = score >= 70 and score < 80
is_D = score >= 60 and score < 70
is_F = score < 60
passed = score >= 60

print(f"Score: {score}")
print(f"Grade A (90+): {is_A}")
print(f"Grade B (80-89): {is_B}")
print(f"Grade C (70-79): {is_C}")
print(f"Grade D (60-69): {is_D}")
print(f"Grade F (<60): {is_F}")
print(f"Passed: {passed}")
print()


# -----------------------------------------------------------------------------
# Exercise 3: Simple Interest Calculator
# -----------------------------------------------------------------------------
principal = float(input("Enter principal amount: "))
rate = float(input("Enter interest rate (%): "))
time = int(input("Enter time (years): "))

simple_interest = (principal * rate * time) / 100
total_amount = principal + simple_interest

print(f"\nPrincipal:    ${principal:,.2f}")
print(f"Rate:         {rate}%")
print(f"Time:         {time} years")
print(f"Interest:     ${simple_interest:,.2f}")
print(f"Total Amount: ${total_amount:,.2f}")
print()


# -----------------------------------------------------------------------------
# Exercise 4: Positive, Negative, or Zero
# -----------------------------------------------------------------------------
number = float(input("Enter a number: "))

is_positive = number > 0
is_negative = number < 0
is_zero = number == 0

print(f"Is positive: {is_positive}")
print(f"Is negative: {is_negative}")
print(f"Is zero: {is_zero}")
print()


# -----------------------------------------------------------------------------
# Exercise 5: Arithmetic Practice
# -----------------------------------------------------------------------------
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print(f"\n===== RESULTS =====")
print(f"{num1} + {num2}  = {num1 + num2}")
print(f"{num1} - {num2}  = {num1 - num2}")
print(f"{num1} * {num2}  = {num1 * num2}")
print(f"{num1} / {num2}  = {num1 / num2}")
print(f"{num1} // {num2} = {num1 // num2}")
print(f"{num1} % {num2}  = {num1 % num2}")
print(f"{num1} ** {num2} = {num1 ** num2}")
print()


# -----------------------------------------------------------------------------
# Exercise 6: Discount Calculator
# -----------------------------------------------------------------------------
original_price = float(input("Enter original price: $"))
discount_percent = float(input("Enter discount percentage: "))

discount_amount = original_price * discount_percent / 100
final_price = original_price - discount_amount
is_bargain = final_price < 50

print(f"\nOriginal price: ${original_price:.2f}")
print(f"Discount ({discount_percent:.0f}%): -${discount_amount:.2f}")
print(f"Final price:    ${final_price:.2f}")
print(f"Is a bargain (under $50)? {is_bargain}")
print()


# -----------------------------------------------------------------------------
# Exercise 7: Eligibility Checker
# -----------------------------------------------------------------------------
age = int(input("Enter your age: "))
has_license = input("Do you have a license? (yes/no): ") == "yes"
has_insurance = input("Do you have insurance? (yes/no): ") == "yes"

can_drive = age >= 18 and has_license
can_rent = age >= 21 and has_license and has_insurance
is_minor = age < 18
is_senior = age >= 65
gets_discount = is_minor or is_senior

print(f"\nCan drive: {can_drive}")
print(f"Can rent a car: {can_rent}")
print(f"Is a minor: {is_minor}")
print(f"Is a senior: {is_senior}")
print(f"Gets age discount: {gets_discount}")
print()


# -----------------------------------------------------------------------------
# Exercise 8: Assignment Operators Practice
# -----------------------------------------------------------------------------
value = 100
print(f"Starting value: {value}")

value += 50
print(f"After += 50:  {value}")       # 150

value -= 30
print(f"After -= 30:  {value}")       # 120

value *= 2
print(f"After *= 2:   {value}")       # 240

value //= 3
print(f"After //= 3:  {value}")       # 80

value %= 7
print(f"After %= 7:   {value}")       # 3

value **= 2
print(f"After **= 2:  {value}")       # 9
print()


# -----------------------------------------------------------------------------
# Exercise 9: Time Converter
# -----------------------------------------------------------------------------
total_seconds = int(input("Enter total seconds: "))

hours = total_seconds // 3600
remaining = total_seconds % 3600
minutes = remaining // 60
seconds = remaining % 60

print(f"{total_seconds} seconds = {hours} hour(s), {minutes} minute(s), {seconds} second(s)")
print()


# -----------------------------------------------------------------------------
# Exercise 10: Number Properties Analyzer
# -----------------------------------------------------------------------------
n = int(input("Enter a positive integer: "))

is_even = n % 2 == 0
is_odd = not is_even
is_positive = n > 0
is_negative = n < 0
is_zero = n == 0
div_by_3 = n % 3 == 0
div_by_5 = n % 5 == 0
div_by_both = div_by_3 and div_by_5
div_by_either = div_by_3 or div_by_5
is_perfect_square = int(n ** 0.5) ** 2 == n
square = n ** 2
cube = n ** 3

print(f"\n=== Number Analysis: {n} ===")
print(f"Even: {is_even}")
print(f"Odd: {is_odd}")
print(f"Positive: {is_positive}")
print(f"Divisible by 3: {div_by_3}")
print(f"Divisible by 5: {div_by_5}")
print(f"Divisible by 3 AND 5: {div_by_both}")
print(f"Divisible by 3 OR 5: {div_by_either}")
print(f"Perfect square: {is_perfect_square}")
print(f"Square ({n}²): {square}")
print(f"Cube ({n}³): {cube}")
