"""
Phase 12: Modules & Packages — Solutions
==========================================
Complete solutions with explanations for all exercises.
"""

import random
import string
import math
import os
import time
from datetime import date, datetime, timedelta


# =============================================================================
# EXERCISE 1: Dice Simulator ⭐
# =============================================================================

def roll_dice(num_dice=1, sides=6):
    """
    Roll dice and return results.
    
    Parameters:
        num_dice (int): Number of dice to roll
        sides (int): Number of sides on each die
    
    Returns:
        list: Results of each die roll
    """
    return [random.randint(1, sides) for _ in range(num_dice)]

def dice_stats(rolls):
    """
    Calculate statistics for dice rolls.
    
    Returns a dictionary with total, min, max, and average.
    """
    return {
        "total": sum(rolls),
        "min": min(rolls),
        "max": max(rolls),
        "average": round(sum(rolls) / len(rolls), 2)
    }

def simulate_rolls(num_simulations=1000, num_dice=2, sides=6):
    """
    Simulate many dice rolls and return frequency of each total.
    
    Returns:
        dict: {total: frequency}
    """
    frequency = {}
    for _ in range(num_simulations):
        total = sum(roll_dice(num_dice, sides))
        frequency[total] = frequency.get(total, 0) + 1
    return frequency

# Test
print("=" * 50)
print("EXERCISE 1: Dice Simulator")
print("=" * 50)

print(f"Single die: {roll_dice()}")
print(f"3 dice: {roll_dice(3)}")
print(f"2d20: {roll_dice(2, 20)}")

rolls = roll_dice(5)
print(f"\nRolled 5 dice: {rolls}")
print(f"Stats: {dice_stats(rolls)}")

print("\nSimulating 10,000 rolls of 2d6:")
freq = simulate_rolls(10000, 2, 6)
for total in sorted(freq.keys()):
    bar = "█" * (freq[total] // 50)
    print(f"  {total:>2}: {freq[total]:>5} {bar}")
print()


# =============================================================================
# EXERCISE 2: Random Password Generator ⭐⭐
# =============================================================================

def generate_password(length=12, use_upper=True, use_lower=True,
                      use_digits=True, use_special=True):
    """
    Generate a random password with specified character types.
    Ensures at least one character of each enabled type.
    """
    if length < 4:
        raise ValueError("Password length must be at least 4")

    # Build the character pool and mandatory characters
    char_pool = ""
    mandatory = []

    if use_upper:
        char_pool += string.ascii_uppercase
        mandatory.append(random.choice(string.ascii_uppercase))
    if use_lower:
        char_pool += string.ascii_lowercase
        mandatory.append(random.choice(string.ascii_lowercase))
    if use_digits:
        char_pool += string.digits
        mandatory.append(random.choice(string.digits))
    if use_special:
        char_pool += string.punctuation
        mandatory.append(random.choice(string.punctuation))

    if not char_pool:
        raise ValueError("At least one character type must be enabled")

    # Fill the rest with random characters from the pool
    remaining_length = length - len(mandatory)
    password_chars = mandatory + [random.choice(char_pool) for _ in range(remaining_length)]

    # Shuffle to mix up the mandatory characters
    random.shuffle(password_chars)

    return ''.join(password_chars)

def generate_multiple_passwords(count=5, **kwargs):
    """Generate multiple passwords with the same settings."""
    return [generate_password(**kwargs) for _ in range(count)]

def check_password_has_variety(password):
    """Check what character types are present in a password."""
    return {
        "uppercase": any(c.isupper() for c in password),
        "lowercase": any(c.islower() for c in password),
        "digits": any(c.isdigit() for c in password),
        "special": any(c in string.punctuation for c in password)
    }

# Test
print("=" * 50)
print("EXERCISE 2: Random Password Generator")
print("=" * 50)

print("Generated passwords:")
for _ in range(5):
    pwd = generate_password()
    variety = check_password_has_variety(pwd)
    all_types = all(variety.values())
    print(f"  {pwd}  {'✅' if all_types else '❌'}")

print("\nPasswords without special characters:")
for pwd in generate_multiple_passwords(3, length=10, use_special=False):
    print(f"  {pwd}")

print("\nLong passwords (20 chars):")
for pwd in generate_multiple_passwords(3, length=20):
    print(f"  {pwd}")
print()


# =============================================================================
# EXERCISE 3: Birthday Calculator ⭐⭐
# =============================================================================

def calculate_age(birth_date_str, date_format="%d/%m/%Y"):
    """
    Calculate detailed age information from a birth date string.
    
    Returns a dictionary with years, months, days, and next birthday info.
    """
    birth_date = datetime.strptime(birth_date_str, date_format).date()
    today = date.today()

    # Calculate age in years
    age_years = today.year - birth_date.year
    # Adjust if birthday hasn't occurred yet this year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age_years -= 1

    # Total days lived
    total_days = (today - birth_date).days

    # Approximate months
    total_months = age_years * 12 + (today.month - birth_date.month)
    if today.day < birth_date.day:
        total_months -= 1

    # Next birthday
    next_birthday = date(today.year, birth_date.month, birth_date.day)
    if next_birthday <= today:
        next_birthday = date(today.year + 1, birth_date.month, birth_date.day)
    days_until = (next_birthday - today).days

    return {
        "years": age_years,
        "months": total_months,
        "days": total_days,
        "next_birthday": next_birthday.strftime(date_format),
        "days_until_birthday": days_until
    }

def get_day_of_week(date_str, date_format="%d/%m/%Y"):
    """Return the day of the week for a given date string."""
    parsed_date = datetime.strptime(date_str, date_format)
    return parsed_date.strftime("%A")

def days_between(date1_str, date2_str, date_format="%d/%m/%Y"):
    """Return the absolute number of days between two dates."""
    date1 = datetime.strptime(date1_str, date_format).date()
    date2 = datetime.strptime(date2_str, date_format).date()
    return abs((date2 - date1).days)

# Test
print("=" * 50)
print("EXERCISE 3: Birthday Calculator")
print("=" * 50)

info = calculate_age("15/05/2000")
print("Age info for birthday 15/05/2000:")
for key, value in info.items():
    print(f"  {key}: {value}")

print(f"\n01/01/2000 was a: {get_day_of_week('01/01/2000')}")
print(f"15/08/1947 was a: {get_day_of_week('15/08/1947')}")
print(f"25/12/2024 was a: {get_day_of_week('25/12/2024')}")

print(f"\nDays between 01/01/2024 and 31/12/2024: {days_between('01/01/2024', '31/12/2024')}")
print()


# =============================================================================
# EXERCISE 4: File Explorer ⭐⭐
# =============================================================================

def explore_directory(path="."):
    """
    Explore a directory and return detailed information about its contents.
    """
    result = {
        "files": [],
        "directories": [],
        "total_files": 0,
        "total_dirs": 0,
        "total_size": 0
    }

    try:
        items = sorted(os.listdir(path))
    except PermissionError:
        print(f"  Permission denied: {path}")
        return result
    except FileNotFoundError:
        print(f"  Directory not found: {path}")
        return result

    print(f"\n  Contents of '{os.path.abspath(path)}':")
    print(f"  {'Type':<6} {'Size':>10}  {'Name'}")
    print(f"  {'-'*6} {'-'*10}  {'-'*30}")

    for item in items:
        full_path = os.path.join(path, item)

        if os.path.isdir(full_path):
            result["directories"].append(item)
            result["total_dirs"] += 1
            print(f"  {'📁':<6} {'---':>10}  {item}/")
        elif os.path.isfile(full_path):
            size = os.path.getsize(full_path)
            result["files"].append(item)
            result["total_files"] += 1
            result["total_size"] += size
            size_str = _format_size(size)
            print(f"  {'📄':<6} {size_str:>10}  {item}")

    return result

def _format_size(size_bytes):
    """Convert bytes to human-readable string."""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} KB"
    elif size_bytes < 1024 * 1024 * 1024:
        return f"{size_bytes / (1024 * 1024):.1f} MB"
    else:
        return f"{size_bytes / (1024 * 1024 * 1024):.1f} GB"

def find_files_by_extension(path=".", extension=".py"):
    """Find all files with a given extension in the directory."""
    try:
        all_items = os.listdir(path)
        matching = [
            item for item in sorted(all_items)
            if os.path.isfile(os.path.join(path, item))
            and item.endswith(extension)
        ]
        return matching
    except (PermissionError, FileNotFoundError):
        return []

def get_file_info(filepath):
    """Get detailed information about a file."""
    exists = os.path.exists(filepath)

    if not exists:
        return {
            "name": os.path.basename(filepath),
            "extension": os.path.splitext(filepath)[1],
            "size_bytes": 0,
            "size_readable": "0 B",
            "exists": False
        }

    size = os.path.getsize(filepath)
    name, ext = os.path.splitext(os.path.basename(filepath))

    return {
        "name": os.path.basename(filepath),
        "extension": ext,
        "size_bytes": size,
        "size_readable": _format_size(size),
        "exists": True
    }

# Test
print("=" * 50)
print("EXERCISE 4: File Explorer")
print("=" * 50)

info = explore_directory(".")
print(f"\n  Summary: {info['total_files']} files, {info['total_dirs']} directories")
print(f"  Total size: {_format_size(info['total_size'])}")

py_files = find_files_by_extension(".", ".py")
print(f"\n  Python files found: {py_files}")

for f in py_files[:3]:
    fi = get_file_info(f)
    print(f"    {fi['name']}: {fi['size_readable']}")
print()


# =============================================================================
# EXERCISE 5: Math Quiz Generator ⭐⭐⭐
# =============================================================================

def generate_question(difficulty="easy"):
    """
    Generate a random math question based on difficulty.
    
    Returns:
        tuple: (question_string, correct_answer)
    """
    if difficulty == "easy":
        a = random.randint(1, 20)
        b = random.randint(1, 20)
        op = random.choice(["+", "-"])
        if op == "+":
            return f"{a} + {b}", a + b
        else:
            # Ensure non-negative result
            if a < b:
                a, b = b, a
            return f"{a} - {b}", a - b

    elif difficulty == "medium":
        op = random.choice(["×", "÷"])
        if op == "×":
            a = random.randint(2, 12)
            b = random.randint(2, 12)
            return f"{a} × {b}", a * b
        else:
            # Generate clean division
            answer = random.randint(2, 12)
            b = random.randint(2, 12)
            a = answer * b
            return f"{a} ÷ {b}", answer

    elif difficulty == "hard":
        question_type = random.choice(["sqrt", "power", "factorial"])

        if question_type == "sqrt":
            perfect_squares = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144]
            n = random.choice(perfect_squares)
            return f"√{n}", int(math.sqrt(n))

        elif question_type == "power":
            base = random.randint(2, 10)
            exp = random.randint(2, 4)
            return f"{base}^{exp}", base ** exp

        elif question_type == "factorial":
            n = random.randint(3, 7)
            return f"{n}!", math.factorial(n)

    return "1 + 1", 2  # Fallback

def run_quiz(num_questions=5, difficulty="easy"):
    """
    Run an interactive math quiz.
    
    Returns a dictionary with score, total, percentage, and time.
    """
    print(f"\n  🎯 MATH QUIZ — {difficulty.upper()} ({num_questions} questions)")
    print("  " + "=" * 40)

    score = 0
    start_time = time.time()

    for i in range(1, num_questions + 1):
        question, correct_answer = generate_question(difficulty)

        try:
            user_answer = int(input(f"  Q{i}: {question} = "))
        except ValueError:
            user_answer = None

        if user_answer == correct_answer:
            print("    ✅ Correct!")
            score += 1
        else:
            print(f"    ❌ Wrong! The answer was {correct_answer}")

    elapsed = round(time.time() - start_time, 1)
    percentage = round((score / num_questions) * 100, 1)

    results = {
        "score": score,
        "total": num_questions,
        "percentage": percentage,
        "time_seconds": elapsed
    }

    return results

def generate_quiz_report(results):
    """Print a formatted quiz report."""
    percentage = results["percentage"]

    # Determine grade
    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "F"

    print(f"\n  ╔══════════════════════════════════╗")
    print(f"  ║         QUIZ RESULTS             ║")
    print(f"  ╚══════════════════════════════════╝")
    print(f"  Score:      {results['score']}/{results['total']}")
    print(f"  Percentage: {percentage}%")
    print(f"  Grade:      {grade}")
    print(f"  Time:       {results['time_seconds']}s")

    if percentage == 100:
        print("  🏆 Perfect score! Amazing!")
    elif percentage >= 80:
        print("  🌟 Great job!")
    elif percentage >= 60:
        print("  👍 Good effort!")
    else:
        print("  📚 Keep practicing!")

# Test (non-interactive)
print("=" * 50)
print("EXERCISE 5: Math Quiz Generator")
print("=" * 50)

for diff in ["easy", "medium", "hard"]:
    print(f"\n{diff.upper()} sample questions:")
    for _ in range(3):
        q, a = generate_question(diff)
        print(f"  Q: {q} = {a}")

# Demo report with simulated results
demo_results = {"score": 4, "total": 5, "percentage": 80.0, "time_seconds": 23.5}
generate_quiz_report(demo_results)
print()


# =============================================================================
# BONUS: Create Your Own Utility Module ⭐⭐⭐
# =============================================================================

print("=" * 50)
print("BONUS: Utility Module")
print("=" * 50)

# Create the module file
module_code = '''"""
my_utils.py — A collection of useful utility functions.
"""

import random


def format_number(n):
    """Format a number with commas: 1000000 → '1,000,000'"""
    return f"{n:,}"


def format_filesize(size_bytes):
    """Convert bytes to human-readable format."""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 ** 2:
        return f"{size_bytes / 1024:.2f} KB"
    elif size_bytes < 1024 ** 3:
        return f"{size_bytes / 1024**2:.2f} MB"
    else:
        return f"{size_bytes / 1024**3:.2f} GB"


def format_duration(seconds):
    """Convert seconds to readable duration: 3661 → '1h 1m 1s'"""
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60

    parts = []
    if hours > 0:
        parts.append(f"{hours}h")
    if minutes > 0:
        parts.append(f"{minutes}m")
    if secs > 0 or not parts:
        parts.append(f"{secs}s")

    return " ".join(parts)


def random_color():
    """Return a random hex color code: '#A3F2C1'"""
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return f"#{r:02X}{g:02X}{b:02X}"


def slugify(text):
    """Convert text to URL-friendly slug: 'Hello World!' → 'hello-world'"""
    # Convert to lowercase
    slug = text.lower().strip()
    # Replace spaces with hyphens
    slug = slug.replace(" ", "-")
    # Remove non-alphanumeric characters (except hyphens)
    slug = "".join(c for c in slug if c.isalnum() or c == "-")
    # Remove consecutive hyphens
    while "--" in slug:
        slug = slug.replace("--", "-")
    # Remove leading/trailing hyphens
    slug = slug.strip("-")
    return slug


if __name__ == "__main__":
    print("Testing my_utils module:")
    print(f"  format_number(1000000) = {format_number(1000000)}")
    print(f"  format_filesize(1536) = {format_filesize(1536)}")
    print(f"  format_duration(3661) = {format_duration(3661)}")
    print(f"  random_color() = {random_color()}")
    print(f"  slugify(\\'Hello World!\\') = {slugify(\\'Hello World!\\')}")
'''

# Write the module
with open("my_utils.py", "w") as f:
    f.write(module_code)

print("Created 'my_utils.py' module!")

# Import and test it
import my_utils

print(f"  format_number(1000000) = {my_utils.format_number(1000000)}")
print(f"  format_number(9876543) = {my_utils.format_number(9876543)}")

print(f"  format_filesize(512) = {my_utils.format_filesize(512)}")
print(f"  format_filesize(1536) = {my_utils.format_filesize(1536)}")
print(f"  format_filesize(2500000) = {my_utils.format_filesize(2500000)}")

print(f"  format_duration(45) = {my_utils.format_duration(45)}")
print(f"  format_duration(3661) = {my_utils.format_duration(3661)}")
print(f"  format_duration(7200) = {my_utils.format_duration(7200)}")

print(f"  random_color() = {my_utils.random_color()}")
print(f"  random_color() = {my_utils.random_color()}")

print(f"  slugify('Hello World!') = {my_utils.slugify('Hello World!')}")
print(f"  slugify('Python is AMAZING!!!') = {my_utils.slugify('Python is AMAZING!!!')}")
print(f"  slugify('  Spaces  &  Symbols!@#  ') = {my_utils.slugify('  Spaces  &  Symbols!@#  ')}")

# Clean up
os.remove("my_utils.py")
print("\nAll solutions completed! ✅")
