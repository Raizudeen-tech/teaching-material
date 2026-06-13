"""
Phase 11: File Handling — Code Examples
=========================================
Learn how to read from and write to files in Python.

NOTE: This script creates temporary files for demonstration.
      They are cleaned up at the end.
"""

import os
import csv

# We'll work in a temporary directory to keep things clean
DEMO_DIR = "file_handling_demo"
os.makedirs(DEMO_DIR, exist_ok=True)


# =============================================================================
# 1. WRITING TO A FILE (mode "w")
# =============================================================================

print("--- 1. Writing to a file ---")

# "w" mode: Write — creates the file if it doesn't exist,
#                     overwrites if it does!
filepath = os.path.join(DEMO_DIR, "hello.txt")

with open(filepath, "w") as f:
    f.write("Hello, World!\n")
    f.write("Welcome to file handling in Python.\n")
    f.write("This is the third line.\n")

print(f"File '{filepath}' created successfully!")

# ⚠️ WARNING: "w" mode erases existing content!
# If you run this again, the old content is GONE
with open(filepath, "w") as f:
    f.write("This REPLACED all previous content!\n")
    f.write("The old lines are gone.\n")

print(f"File overwritten with new content.\n")


# =============================================================================
# 2. READING FROM A FILE (mode "r")
# =============================================================================

print("--- 2. Reading from a file ---")

# Method 1: read() — reads the ENTIRE file as one string
print("Method 1 — read() (entire file):")
with open(filepath, "r") as f:
    content = f.read()
    print(f"  Content:\n  {repr(content)}")
    # repr() shows \n characters visually so you can see them
print()

# Let's write a multi-line file for better demonstrations
filepath = os.path.join(DEMO_DIR, "poem.txt")
with open(filepath, "w") as f:
    f.write("Roses are red,\n")
    f.write("Violets are blue,\n")
    f.write("Python is awesome,\n")
    f.write("And so are you!\n")

# Method 2: readline() — reads ONE line at a time
print("Method 2 — readline() (one line at a time):")
with open(filepath, "r") as f:
    line1 = f.readline()    # Reads first line
    line2 = f.readline()    # Reads second line
    print(f"  Line 1: {line1.strip()}")
    print(f"  Line 2: {line2.strip()}")
    # .strip() removes the \n at the end
print()

# Method 3: readlines() — reads ALL lines into a list
print("Method 3 — readlines() (all lines as list):")
with open(filepath, "r") as f:
    lines = f.readlines()
    print(f"  Lines: {lines}")
    # Each element still has \n at the end
    print(f"  Number of lines: {len(lines)}")
print()

# Method 4: Iterate directly (MOST PYTHONIC WAY)
print("Method 4 — Iterating over file (most Pythonic):")
with open(filepath, "r") as f:
    for line_number, line in enumerate(f, 1):
        print(f"  Line {line_number}: {line.strip()}")
print()


# =============================================================================
# 3. APPENDING TO A FILE (mode "a")
# =============================================================================

print("--- 3. Appending to a file ---")

# "a" mode: Append — adds to the END of the file
# Does NOT erase existing content
filepath = os.path.join(DEMO_DIR, "journal.txt")

# Create initial content
with open(filepath, "w") as f:
    f.write("Day 1: Started learning Python.\n")

# Append more entries
with open(filepath, "a") as f:
    f.write("Day 2: Learned about functions.\n")

with open(filepath, "a") as f:
    f.write("Day 3: Learned about file handling!\n")

# Read and display
with open(filepath, "r") as f:
    print(f.read())


# =============================================================================
# 4. WRITE + READ (mode "r+")
# =============================================================================

print("--- 4. Read and Write mode (r+) ---")

filepath = os.path.join(DEMO_DIR, "rplus_demo.txt")

# First create a file
with open(filepath, "w") as f:
    f.write("Line 1: Original\n")
    f.write("Line 2: Original\n")

# Open in r+ mode — read and write
with open(filepath, "r+") as f:
    # Read current content
    content = f.read()
    print(f"  Before: {repr(content)}")

    # Go back to the beginning
    f.seek(0)

    # Write new content (overwrites from current position)
    f.write("Line 1: MODIFIED\n")

# Read to verify
with open(filepath, "r") as f:
    print(f"  After:  {repr(f.read())}")
print()


# =============================================================================
# 5. WRITING A LIST OF STRINGS (writelines)
# =============================================================================

print("--- 5. writelines() ---")

filepath = os.path.join(DEMO_DIR, "shopping.txt")

shopping_list = [
    "Milk\n",
    "Bread\n",
    "Eggs\n",
    "Butter\n",
    "Cheese\n",
]

# writelines() writes each string in the list
# Note: YOU must include \n — writelines doesn't add it!
with open(filepath, "w") as f:
    f.writelines(shopping_list)

with open(filepath, "r") as f:
    print("  Shopping List:")
    for item in f:
        print(f"    - {item.strip()}")
print()


# =============================================================================
# 6. THE CONTEXT MANAGER (with statement) — WHY IT MATTERS
# =============================================================================

print("--- 6. Why use 'with' statement? ---")

filepath = os.path.join(DEMO_DIR, "context_demo.txt")

# ❌ Without 'with' — risky! If error occurs, file may not close
print("  Without 'with' (not recommended):")
f = open(filepath, "w")
f.write("Written without context manager\n")
f.close()   # You MUST remember this! Easy to forget.
print("    File written and manually closed.")

# ✅ With 'with' — safe! File closes automatically
print("  With 'with' (recommended):")
with open(filepath, "w") as f:
    f.write("Written with context manager\n")
    # Even if an error happens here, the file will be closed!
print("    File written and automatically closed.")

# The 'with' statement ensures the file is closed even if an exception occurs:
print("  With 'with' and an error:")
try:
    with open(filepath, "w") as f:
        f.write("Before error\n")
        # Simulating an error:
        # result = 1 / 0  # This would cause ZeroDivisionError
        f.write("After (no error occurred)\n")
except ZeroDivisionError:
    pass
print(f"    File closed? {f.closed}")   # True — closed automatically!
print()


# =============================================================================
# 7. FILE CURSOR POSITION (seek and tell)
# =============================================================================

print("--- 7. File cursor position ---")

filepath = os.path.join(DEMO_DIR, "cursor_demo.txt")
with open(filepath, "w") as f:
    f.write("ABCDEFGHIJ")

with open(filepath, "r") as f:
    # tell() shows cursor position
    print(f"  Cursor position: {f.tell()}")  # 0 (beginning)

    # Read first 3 characters
    data = f.read(3)
    print(f"  Read 3 chars: '{data}'")
    print(f"  Cursor position: {f.tell()}")  # 3

    # Read next 4 characters
    data = f.read(4)
    print(f"  Read 4 more: '{data}'")
    print(f"  Cursor position: {f.tell()}")  # 7

    # seek() moves cursor to a position
    f.seek(0)   # Go back to the beginning
    print(f"  After seek(0): {f.tell()}")   # 0

    # Read everything from the beginning
    data = f.read()
    print(f"  Full content: '{data}'")
print()


# =============================================================================
# 8. WORKING WITH FILE PATHS
# =============================================================================

print("--- 8. Working with file paths ---")

# Current working directory
print(f"  Current directory: {os.getcwd()}")

# Join path components (platform-independent)
path = os.path.join("folder", "subfolder", "file.txt")
print(f"  Joined path: {path}")

# Check if file/directory exists
print(f"  Does '{DEMO_DIR}' exist? {os.path.exists(DEMO_DIR)}")
print(f"  Is it a directory? {os.path.isdir(DEMO_DIR)}")

# Get file name and extension
sample_path = "/home/user/documents/report.txt"
print(f"  Basename of '{sample_path}': {os.path.basename(sample_path)}")
print(f"  Directory: {os.path.dirname(sample_path)}")

name, ext = os.path.splitext("report.txt")
print(f"  Name: '{name}', Extension: '{ext}'")

# List files in a directory
print(f"\n  Files in '{DEMO_DIR}':")
for filename in sorted(os.listdir(DEMO_DIR)):
    filepath = os.path.join(DEMO_DIR, filename)
    size = os.path.getsize(filepath)
    print(f"    {filename} ({size} bytes)")
print()


# =============================================================================
# 9. CSV FILES
# =============================================================================

print("--- 9. CSV file handling ---")

csv_path = os.path.join(DEMO_DIR, "students.csv")

# Writing CSV
print("  Writing CSV file...")
with open(csv_path, "w", newline="") as f:
    writer = csv.writer(f)
    # Write header
    writer.writerow(["Name", "Age", "Grade", "City"])
    # Write data rows
    writer.writerow(["Alice", 20, "A", "Delhi"])
    writer.writerow(["Bob", 22, "B+", "Mumbai"])
    writer.writerow(["Charlie", 21, "A+", "Bangalore"])
    writer.writerow(["Diana", 23, "B", "Chennai"])

# Reading CSV
print("  Reading CSV file:")
with open(csv_path, "r") as f:
    reader = csv.reader(f)
    header = next(reader)   # Read the header row
    print(f"    Header: {header}")
    for row in reader:
        print(f"    {row[0]:10} | Age: {row[1]} | Grade: {row[2]} | City: {row[3]}")
print()

# Using DictReader — each row becomes a dictionary
print("  Reading with DictReader:")
with open(csv_path, "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(f"    {row['Name']} from {row['City']} got grade {row['Grade']}")
print()

# Using DictWriter
print("  Writing with DictWriter...")
csv_path2 = os.path.join(DEMO_DIR, "products.csv")
fieldnames = ["Product", "Price", "Quantity"]

with open(csv_path2, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()   # Write the header row
    writer.writerow({"Product": "Laptop", "Price": 50000, "Quantity": 10})
    writer.writerow({"Product": "Mouse", "Price": 500, "Quantity": 100})
    writer.writerow({"Product": "Keyboard", "Price": 1500, "Quantity": 50})

with open(csv_path2, "r") as f:
    print(f"  {f.read()}")


# =============================================================================
# 10. PRACTICAL EXAMPLE: SIMPLE CONTACT BOOK (File-Based)
# =============================================================================

print("--- 10. Practical: Simple Contact Book ---")

contacts_file = os.path.join(DEMO_DIR, "contacts.txt")

def add_contact(name, phone, email):
    """Add a contact to the file."""
    with open(contacts_file, "a") as f:
        f.write(f"{name},{phone},{email}\n")
    print(f"  Added: {name}")

def list_contacts():
    """List all contacts from the file."""
    if not os.path.exists(contacts_file):
        print("  No contacts found.")
        return

    print("  --- Contacts ---")
    with open(contacts_file, "r") as f:
        for line in f:
            parts = line.strip().split(",")
            if len(parts) == 3:
                name, phone, email = parts
                print(f"    Name: {name}, Phone: {phone}, Email: {email}")

def search_contact(search_name):
    """Search for a contact by name."""
    if not os.path.exists(contacts_file):
        print("  No contacts file found.")
        return None

    with open(contacts_file, "r") as f:
        for line in f:
            parts = line.strip().split(",")
            if len(parts) == 3 and parts[0].lower() == search_name.lower():
                return {"name": parts[0], "phone": parts[1], "email": parts[2]}
    return None

# Demo the contact book
# Clear any existing contacts file for a clean demo
if os.path.exists(contacts_file):
    os.remove(contacts_file)

add_contact("Alice", "9876543210", "alice@email.com")
add_contact("Bob", "8765432109", "bob@email.com")
add_contact("Charlie", "7654321098", "charlie@email.com")

list_contacts()

result = search_contact("Bob")
if result:
    print(f"\n  Found: {result['name']} — {result['phone']}")
else:
    print("  Not found.")
print()


# =============================================================================
# 11. PRACTICAL EXAMPLE: WORD COUNTER
# =============================================================================

print("--- 11. Practical: Word Counter ---")

# Create a sample text file
text_file = os.path.join(DEMO_DIR, "sample_text.txt")
with open(text_file, "w") as f:
    f.write("Python is a great programming language.\n")
    f.write("Python is easy to learn and use.\n")
    f.write("Many developers love Python for its simplicity.\n")
    f.write("Python can be used for web development, data science, and more.\n")

def count_words(filename):
    """Count word frequencies in a file."""
    word_counts = {}

    with open(filename, "r") as f:
        for line in f:
            # Convert to lowercase and split into words
            words = line.lower().strip().split()
            for word in words:
                # Remove punctuation from the word
                clean_word = word.strip(".,!?;:'\"()[]")
                if clean_word:
                    word_counts[clean_word] = word_counts.get(clean_word, 0) + 1

    return word_counts

# Count and display word frequencies
word_freq = count_words(text_file)

# Sort by frequency (most common first)
sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)

print("  Top 10 most frequent words:")
for word, count in sorted_words[:10]:
    bar = "█" * count
    print(f"    {word:15} {count:>3} {bar}")
print()


# =============================================================================
# CLEANUP: Remove demo files
# =============================================================================

print("--- Cleanup ---")
import shutil
shutil.rmtree(DEMO_DIR)
print(f"  Removed '{DEMO_DIR}' directory and all demo files.")
print("\nAll examples completed! ✅")
