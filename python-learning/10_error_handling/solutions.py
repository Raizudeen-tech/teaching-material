"""
Phase 10: Error Handling — Solutions
======================================
Complete solutions with explanations for all exercises.
"""

import os


# =============================================================================
# EXERCISE 1: Safe Division ⭐
# =============================================================================

def safe_divide(a, b):
    """
    Safely divide a by b with error handling.
    Returns result rounded to 2 decimal places, or an error message.
    """
    try:
        result = a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except TypeError:
        return "Error: Both inputs must be numbers"
    else:
        return round(result, 2)

# Test
print("=" * 50)
print("EXERCISE 1: Safe Division")
print("=" * 50)
print(safe_divide(10, 3))       # 3.33
print(safe_divide(10, 0))       # Error: Cannot divide by zero
print(safe_divide("10", 3))     # Error: Both inputs must be numbers
print(safe_divide(100, 7))      # 14.29
print()


# =============================================================================
# EXERCISE 2: Safe Calculator ⭐⭐
# =============================================================================

def safe_calculator(expression_str):
    """
    Parse and calculate a simple math expression string.
    Format: "number operator number" (e.g., "10 + 5")
    """
    # First, try to split the expression
    try:
        parts = expression_str.split(" ")
    except AttributeError:
        return "Error: Input must be a string"

    # Check format: must have exactly 3 parts
    if len(parts) != 3:
        return "Error: Invalid expression format"

    # Extract parts
    num1_str, operator, num2_str = parts

    # Check for valid operator
    valid_operators = ["+", "-", "*", "/"]
    if operator not in valid_operators:
        return f"Error: Unknown operator '{operator}'"

    # Try to convert numbers
    try:
        num1 = float(num1_str)
        num2 = float(num2_str)
    except ValueError:
        return "Error: Invalid numbers"

    # Perform calculation
    try:
        if operator == "+":
            return num1 + num2
        elif operator == "-":
            return num1 - num2
        elif operator == "*":
            return num1 * num2
        elif operator == "/":
            return num1 / num2
    except ZeroDivisionError:
        return "Error: Division by zero"

# Test
print("=" * 50)
print("EXERCISE 2: Safe Calculator")
print("=" * 50)
test_expressions = [
    "10 + 5", "20 - 8", "6 * 7", "10 / 3",
    "10 / 0", "abc + 5", "10 % 5", "hello",
]
for expr in test_expressions:
    print(f"  '{expr}' → {safe_calculator(expr)}")
print()


# =============================================================================
# EXERCISE 3: Robust Input Validator ⭐⭐
# =============================================================================

def get_valid_integer(prompt, min_val=None, max_val=None):
    """
    Keep asking until a valid integer within bounds is entered.
    """
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a whole number.")
            continue

        # Check minimum bound
        if min_val is not None and value < min_val:
            print(f"Number must be at least {min_val}.")
            continue

        # Check maximum bound
        if max_val is not None and value > max_val:
            print(f"Number must be at most {max_val}.")
            continue

        return value

# Test (demonstrating without interactive input)
print("=" * 50)
print("EXERCISE 3: Robust Input Validator")
print("=" * 50)
print("(Skipping interactive test — function is ready for use)")
print("Usage: get_valid_integer('Enter age: ', min_val=0, max_val=120)")
print()


# =============================================================================
# EXERCISE 4: File Reader with Error Handling ⭐⭐
# =============================================================================

def read_file_safely(filename):
    """
    Read a file safely with comprehensive error handling.
    Returns file content on success, error message on failure.
    """
    try:
        with open(filename, "r") as f:
            content = f.read()
        return content
    except FileNotFoundError:
        return f"Error: File '{filename}' not found"
    except PermissionError:
        return f"Error: Permission denied for '{filename}'"
    except Exception as e:
        return f"Error: Unexpected error - {e}"
    finally:
        print("File operation completed.")

def read_file_lines(filename):
    """
    Read a file and return a list of stripped lines.
    Returns empty list on any error.
    """
    try:
        with open(filename, "r") as f:
            lines = [line.strip() for line in f.readlines() if line.strip()]
        return lines
    except (FileNotFoundError, PermissionError, Exception) as e:
        print(f"Error reading '{filename}': {e}")
        return []

# Test
print("=" * 50)
print("EXERCISE 4: File Reader with Error Handling")
print("=" * 50)

# Create a test file
with open("test_file_solution.txt", "w") as f:
    f.write("Line 1\nLine 2\nLine 3\n")

print(read_file_safely("test_file_solution.txt"))    # Prints file content
print(read_file_safely("nonexistent.txt"))            # Prints error

print(read_file_lines("test_file_solution.txt"))      # ['Line 1', 'Line 2', 'Line 3']
print(read_file_lines("nonexistent.txt"))              # []

# Cleanup
os.remove("test_file_solution.txt")
print()


# =============================================================================
# EXERCISE 5: Age Validator with Custom Exception ⭐⭐⭐
# =============================================================================

class InvalidAgeError(ValueError):
    """Custom exception for invalid age values."""
    def __init__(self, age, message):
        self.age = age
        self.message = message
        super().__init__(f"{message} (got: {age})")

def validate_age(age):
    """
    Validate an age value.
    Raises TypeError if not an integer.
    Raises InvalidAgeError if out of valid range.
    """
    if not isinstance(age, int):
        raise TypeError(f"Age must be an integer, got {type(age).__name__}")
    if age < 0:
        raise InvalidAgeError(age, "Age cannot be negative")
    if age > 150:
        raise InvalidAgeError(age, "Age is unrealistically high")
    return age

def get_age_category(age):
    """
    Get the age category for a given age.
    Returns category string or error message.
    """
    try:
        validated_age = validate_age(age)
    except (TypeError, InvalidAgeError) as e:
        return f"Invalid: {e}"

    if validated_age <= 12:
        return "Child"
    elif validated_age <= 17:
        return "Teenager"
    elif validated_age <= 64:
        return "Adult"
    else:
        return "Senior"

# Test
print("=" * 50)
print("EXERCISE 5: Age Validator with Custom Exception")
print("=" * 50)
test_ages = [5, 15, 30, 70, -3, 200, "twenty", 0, 150]
for age in test_ages:
    print(f"  Age {str(age):>8} → {get_age_category(age)}")
print()


# =============================================================================
# EXERCISE 6: Safe List Operations ⭐⭐
# =============================================================================

def safe_get(lst, index, default=None):
    """
    Safely get an item from a list by index.
    Returns default if index is out of range.
    """
    try:
        return lst[index]
    except IndexError:
        return default

def safe_pop(lst, index=-1):
    """
    Safely pop an item from a list by index.
    Returns None if index is out of range.
    """
    try:
        return lst.pop(index)
    except IndexError:
        return None

def safe_convert_list(str_list):
    """
    Convert a list of strings to integers.
    Returns (valid_numbers, errors).
    """
    valid_numbers = []
    errors = []

    for item in str_list:
        try:
            valid_numbers.append(int(item))
        except (ValueError, TypeError):
            errors.append(item)

    return valid_numbers, errors

# Test
print("=" * 50)
print("EXERCISE 6: Safe List Operations")
print("=" * 50)

# safe_get tests
print("safe_get tests:")
print(f"  safe_get([1,2,3], 1) = {safe_get([1,2,3], 1)}")           # 2
print(f"  safe_get([1,2,3], 10) = {safe_get([1,2,3], 10)}")         # None
print(f"  safe_get([1,2,3], 10, 'N/A') = {safe_get([1,2,3], 10, 'N/A')}")  # N/A

# safe_pop tests
print("safe_pop tests:")
my_list = [1, 2, 3, 4, 5]
print(f"  Popped: {safe_pop(my_list, 2)}, List: {my_list}")         # 3, [1,2,4,5]
print(f"  Popped: {safe_pop(my_list, 10)}, List: {my_list}")        # None, [1,2,4,5]

# safe_convert_list tests
print("safe_convert_list tests:")
valid, errors = safe_convert_list(["1", "2", "abc", "4", "xyz"])
print(f"  Valid: {valid}, Errors: {errors}")   # [1,2,4], ["abc","xyz"]
print()


# =============================================================================
# BONUS: Bank Account with Full Error Handling ⭐⭐⭐
# =============================================================================

class InsufficientFundsError(Exception):
    """Raised when withdrawal exceeds balance."""
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        self.deficit = amount - balance
        super().__init__(
            f"Cannot withdraw ₹{amount}. Balance: ₹{balance}. Short by: ₹{self.deficit}"
        )

class InvalidAmountError(Exception):
    """Raised when transaction amount is invalid."""
    def __init__(self, amount):
        self.amount = amount
        super().__init__(f"Invalid amount: {amount}. Amount must be positive.")

class AccountLockedError(Exception):
    """Raised when operating on a locked account."""
    pass

def create_account(name, initial_balance=0):
    """Create a new bank account."""
    if initial_balance < 0:
        raise InvalidAmountError(initial_balance)
    return {"name": name, "balance": initial_balance, "locked": False}

def deposit(account, amount):
    """Deposit money into an account."""
    if account["locked"]:
        raise AccountLockedError(f"Account '{account['name']}' is locked!")
    if amount <= 0:
        raise InvalidAmountError(amount)
    account["balance"] += amount
    return account["balance"]

def withdraw(account, amount):
    """Withdraw money from an account."""
    if account["locked"]:
        raise AccountLockedError(f"Account '{account['name']}' is locked!")
    if amount <= 0:
        raise InvalidAmountError(amount)
    if amount > account["balance"]:
        raise InsufficientFundsError(account["balance"], amount)
    account["balance"] -= amount
    return account["balance"]

def transfer(from_account, to_account, amount):
    """Transfer money between accounts (atomic operation)."""
    # Withdraw first — if this fails, nothing changes
    withdraw(from_account, amount)
    
    try:
        deposit(to_account, amount)
    except Exception:
        # If deposit fails, reverse the withdrawal
        from_account["balance"] += amount
        raise

    return from_account["balance"], to_account["balance"]

# Test
print("=" * 50)
print("BONUS: Bank Account with Full Error Handling")
print("=" * 50)

alice = create_account("Alice", 1000)
bob = create_account("Bob", 500)

try:
    deposit(alice, 200)
    print(f"After deposit: Alice's balance = ₹{alice['balance']}")    # 1200

    withdraw(bob, 100)
    print(f"After withdrawal: Bob's balance = ₹{bob['balance']}")     # 400

    transfer(alice, bob, 300)
    print(f"After transfer: Alice=₹{alice['balance']}, Bob=₹{bob['balance']}")  # 900, 700

except InsufficientFundsError as e:
    print(f"Insufficient funds: {e}")
except InvalidAmountError as e:
    print(f"Invalid amount: {e}")
except AccountLockedError as e:
    print(f"Account locked: {e}")

# Test error cases
print("\nError cases:")
try:
    withdraw(bob, 10000)
except InsufficientFundsError as e:
    print(f"  {e}")

try:
    deposit(alice, -50)
except InvalidAmountError as e:
    print(f"  {e}")

alice["locked"] = True
try:
    withdraw(alice, 100)
except AccountLockedError as e:
    print(f"  {e}")
