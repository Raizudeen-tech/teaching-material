"""
Phase 10: Error Handling — Code Examples
==========================================
Learn how to handle errors gracefully so your programs don't crash.
"""

# =============================================================================
# 1. BASIC try/except
# =============================================================================

# Without error handling — this would crash if user enters non-numeric input
# number = int(input("Enter a number: "))  # 💥 Crashes if user types "hello"

# With error handling — the program continues gracefully
print("--- Basic try/except ---")
try:
    number = int("hello")   # This will cause a ValueError
    print(f"You entered: {number}")
except ValueError:
    print("That's not a valid number!")
    # Output: That's not a valid number!

print("Program continues running after the error!\n")


# =============================================================================
# 2. COMMON EXCEPTION TYPES
# =============================================================================

print("--- Common Exception Types ---")

# ValueError — wrong value for a type conversion
print("1. ValueError:")
try:
    number = int("abc")
except ValueError as e:
    print(f"   ValueError caught: {e}")

# TypeError — wrong type in an operation
print("2. TypeError:")
try:
    result = "hello" + 5   # Can't add string and integer
except TypeError as e:
    print(f"   TypeError caught: {e}")

# ZeroDivisionError — dividing by zero
print("3. ZeroDivisionError:")
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"   ZeroDivisionError caught: {e}")

# IndexError — list index out of range
print("4. IndexError:")
try:
    my_list = [1, 2, 3]
    value = my_list[10]   # Index 10 doesn't exist
except IndexError as e:
    print(f"   IndexError caught: {e}")

# KeyError — dictionary key doesn't exist
print("5. KeyError:")
try:
    my_dict = {"name": "Alice", "age": 25}
    value = my_dict["salary"]   # Key "salary" doesn't exist
except KeyError as e:
    print(f"   KeyError caught: {e}")

# FileNotFoundError — file doesn't exist
print("6. FileNotFoundError:")
try:
    with open("nonexistent_file_12345.txt", "r") as f:
        data = f.read()
except FileNotFoundError as e:
    print(f"   FileNotFoundError caught: {e}")

print()


# =============================================================================
# 3. MULTIPLE except BLOCKS
# =============================================================================

# Handle different exceptions in different ways

print("--- Multiple except blocks ---")

def safe_divide(a, b):
    """Safely divide two values with comprehensive error handling."""
    try:
        result = a / b
    except ZeroDivisionError:
        print("   Error: Cannot divide by zero!")
        return None
    except TypeError:
        print("   Error: Both values must be numbers!")
        return None
    else:
        # This runs ONLY if no exception occurred
        print(f"   {a} / {b} = {result}")
        return result

safe_divide(10, 3)       # Works fine: 10 / 3 = 3.333...
safe_divide(10, 0)       # ZeroDivisionError handled
safe_divide("10", 3)     # TypeError handled
print()


# =============================================================================
# 4. THE else CLAUSE
# =============================================================================

# 'else' runs only when NO exception occurred in the try block
# It's useful for code that should only run on success

print("--- The else clause ---")

def convert_to_int(value):
    """Try to convert a value to integer."""
    try:
        result = int(value)
    except ValueError:
        print(f"   '{value}' is not a valid number!")
    else:
        # Only runs if conversion was successful
        print(f"   Successfully converted '{value}' to {result}")
        print(f"   Double the value: {result * 2}")

convert_to_int("42")      # Success path — else block runs
convert_to_int("hello")   # Error path — except block runs
print()


# =============================================================================
# 5. THE finally CLAUSE
# =============================================================================

# 'finally' ALWAYS runs, regardless of whether an exception occurred
# Perfect for cleanup operations (closing files, releasing resources)

print("--- The finally clause ---")

def read_file_safely(filename):
    """Demonstrate finally for cleanup."""
    file = None
    try:
        file = open(filename, "r")
        content = file.read()
        print(f"   File content: {content[:50]}...")
    except FileNotFoundError:
        print(f"   File '{filename}' not found!")
    finally:
        # This always runs — cleanup happens regardless of errors
        if file and not file.closed:
            file.close()
            print("   File closed in finally block.")
        print("   finally block executed.")

read_file_safely("nonexistent_file.txt")
print()


# =============================================================================
# 6. THE COMPLETE try/except/else/finally
# =============================================================================

print("--- Complete try/except/else/finally ---")

def process_number(value):
    """
    Full demonstration of try/except/else/finally.
    
    try:     Code that might fail
    except:  Handle specific errors
    else:    Runs only if try succeeded
    finally: Always runs (cleanup)
    """
    print(f"\n   Processing: '{value}'")
    try:
        number = int(value)
        result = 100 / number
    except ValueError:
        print("   ❌ except: Not a valid number!")
    except ZeroDivisionError:
        print("   ❌ except: Cannot divide by zero!")
    else:
        print(f"   ✅ else: 100 / {number} = {result:.2f}")
    finally:
        print("   🔄 finally: This always runs.")

process_number("5")       # Success path
process_number("hello")   # ValueError path
process_number("0")       # ZeroDivisionError path
print()


# =============================================================================
# 7. CATCHING MULTIPLE EXCEPTIONS IN ONE LINE
# =============================================================================

print("--- Catching multiple exceptions together ---")

def parse_and_divide(value, divisor):
    """Demonstrate catching multiple exception types at once."""
    try:
        number = int(value)
        result = number / divisor
        return result
    except (ValueError, ZeroDivisionError, TypeError) as e:
        # Catch any of these exceptions with a single except
        print(f"   Error ({type(e).__name__}): {e}")
        return None

parse_and_divide("abc", 5)     # ValueError
parse_and_divide("10", 0)      # ZeroDivisionError
parse_and_divide("10", "two")  # TypeError
print()


# =============================================================================
# 8. RAISING EXCEPTIONS
# =============================================================================

# Use 'raise' to signal that something went wrong

print("--- Raising exceptions ---")

def set_age(age):
    """
    Set a person's age with validation.
    Raises ValueError if age is invalid.
    """
    if not isinstance(age, int):
        raise TypeError("Age must be an integer!")
    if age < 0:
        raise ValueError("Age cannot be negative!")
    if age > 150:
        raise ValueError("Age seems unrealistic (must be 0-150)!")
    return age

# Test the function with different values
test_ages = [25, -5, 200, "twenty"]
for test_age in test_ages:
    try:
        result = set_age(test_age)
        print(f"   Age set to: {result}")
    except (ValueError, TypeError) as e:
        print(f"   Error for '{test_age}': {e}")

print()


# =============================================================================
# 9. CUSTOM EXCEPTIONS
# =============================================================================

# Create your own exception classes for specific error conditions

print("--- Custom exceptions ---")

class InsufficientFundsError(Exception):
    """Raised when a withdrawal exceeds the account balance."""
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        self.deficit = amount - balance
        super().__init__(
            f"Cannot withdraw ₹{amount}. "
            f"Balance: ₹{balance}. "
            f"Short by: ₹{self.deficit}"
        )

class InvalidAmountError(Exception):
    """Raised when a transaction amount is invalid."""
    pass

class AccountLockedError(Exception):
    """Raised when the account is locked."""
    pass

# Using custom exceptions in a bank account simulation
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.locked = False

    def deposit(self, amount):
        if self.locked:
            raise AccountLockedError(f"Account for {self.owner} is locked!")
        if amount <= 0:
            raise InvalidAmountError("Deposit amount must be positive!")
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if self.locked:
            raise AccountLockedError(f"Account for {self.owner} is locked!")
        if amount <= 0:
            raise InvalidAmountError("Withdrawal amount must be positive!")
        if amount > self.balance:
            raise InsufficientFundsError(self.balance, amount)
        self.balance -= amount
        return self.balance

# Test the bank account
account = BankAccount("Alice", 1000)

# Successful operations
try:
    account.deposit(500)
    print(f"   Deposit successful. Balance: ₹{account.balance}")
    account.withdraw(300)
    print(f"   Withdrawal successful. Balance: ₹{account.balance}")
except Exception as e:
    print(f"   Error: {e}")

# Try to withdraw too much
try:
    account.withdraw(5000)
except InsufficientFundsError as e:
    print(f"   {e}")
    print(f"   (You're short by ₹{e.deficit})")

# Try invalid amount
try:
    account.deposit(-100)
except InvalidAmountError as e:
    print(f"   Invalid amount error: {e}")

# Try with locked account
account.locked = True
try:
    account.withdraw(100)
except AccountLockedError as e:
    print(f"   Account locked error: {e}")

print()


# =============================================================================
# 10. PRACTICAL PATTERN: INPUT VALIDATION LOOP
# =============================================================================

# A very common pattern: keep asking until valid input is received

print("--- Input validation loop pattern ---")

def get_valid_number(prompt, min_val=None, max_val=None):
    """
    Keep asking until the user enters a valid number.
    Optionally enforce minimum and maximum values.
    
    (Using simulated inputs for demonstration)
    """
    simulated_inputs = ["abc", "-5", "150", "25"]
    
    for simulated in simulated_inputs:
        print(f"   Simulated input: '{simulated}'")
        try:
            number = int(simulated)
            if min_val is not None and number < min_val:
                print(f"   ⚠️  Must be at least {min_val}")
                continue
            if max_val is not None and number > max_val:
                print(f"   ⚠️  Must be at most {max_val}")
                continue
            print(f"   ✅ Valid input: {number}")
            return number
        except ValueError:
            print("   ⚠️  Not a valid number, try again")
    
    return None

result = get_valid_number("Enter age: ", min_val=0, max_val=120)
print(f"   Final result: {result}")
print()


# =============================================================================
# 11. NESTED try/except
# =============================================================================

print("--- Nested try/except ---")

def process_data(data):
    """Demonstrate nested try/except blocks."""
    try:
        print(f"   Processing data: {data}")
        
        # Outer try — reading and parsing
        numbers = [int(x) for x in data.split(",")]
        
        try:
            # Inner try — mathematical operation
            average = sum(numbers) / len(numbers)
            print(f"   Numbers: {numbers}")
            print(f"   Average: {average:.2f}")
        except ZeroDivisionError:
            print("   Error: Empty list — cannot calculate average")
            
    except ValueError as e:
        print(f"   Error: Could not parse data — {e}")
    except AttributeError:
        print("   Error: Data must be a string")

process_data("10,20,30,40,50")   # Works fine
process_data("10,20,abc,40")     # ValueError in parsing
process_data(12345)               # AttributeError (not a string)
print()


# =============================================================================
# 12. RE-RAISING EXCEPTIONS
# =============================================================================

print("--- Re-raising exceptions ---")

def log_and_reraise(func, *args):
    """
    Call a function, log any error, and re-raise it.
    Useful for logging errors while letting them propagate.
    """
    try:
        return func(*args)
    except Exception as e:
        print(f"   📝 Logged error: {type(e).__name__}: {e}")
        raise   # Re-raise the same exception

# Demonstrate: the error is logged AND propagated
try:
    log_and_reraise(int, "hello")
except ValueError:
    print("   Caught the re-raised ValueError in outer handler")

print()
print("All examples completed! ✅")
