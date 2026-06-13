"""
Phase 11: File Handling — Solutions
=====================================
Complete solutions with explanations for all exercises.
"""

import os
import csv
from datetime import datetime


# =============================================================================
# EXERCISE 1: Notes App ⭐
# =============================================================================

def create_note(filename, content):
    """Create a new note file with the given content."""
    with open(filename, "w") as f:
        f.write(content)
    print(f"Note created: {filename}")

def read_note(filename):
    """Read and return the content of a note file."""
    try:
        with open(filename, "r") as f:
            return f.read()
    except FileNotFoundError:
        return f"Error: Note '{filename}' not found"

def append_note(filename, content):
    """Append content to an existing note file."""
    with open(filename, "a") as f:
        f.write("\n" + content)
    print(f"Note updated: {filename}")

# Test
print("=" * 50)
print("EXERCISE 1: Notes App")
print("=" * 50)

create_note("my_note.txt", "This is my first note.")
print(read_note("my_note.txt"))
append_note("my_note.txt", "Adding more thoughts.")
print(read_note("my_note.txt"))
print(read_note("nonexistent.txt"))
os.remove("my_note.txt")
print()


# =============================================================================
# EXERCISE 2: Student Record Storage ⭐⭐
# =============================================================================

def add_student(filename, name, age, grade, city):
    """Append a student record to the file."""
    with open(filename, "a") as f:
        f.write(f"{name},{age},{grade},{city}\n")
    print(f"Student added: {name}")

def get_all_students(filename):
    """Read all students from the file and return as list of dicts."""
    students = []
    try:
        with open(filename, "r") as f:
            for line in f:
                line = line.strip()
                if line:
                    parts = line.split(",")
                    if len(parts) == 4:
                        students.append({
                            "name": parts[0],
                            "age": parts[1],
                            "grade": parts[2],
                            "city": parts[3]
                        })
    except FileNotFoundError:
        return []
    return students

def find_student(filename, name):
    """Search for a student by name (case-insensitive)."""
    students = get_all_students(filename)
    for student in students:
        if student["name"].lower() == name.lower():
            return student
    return None

def count_students(filename):
    """Count the number of students in the file."""
    try:
        with open(filename, "r") as f:
            # Count non-empty lines
            return sum(1 for line in f if line.strip())
    except FileNotFoundError:
        return 0

# Test
print("=" * 50)
print("EXERCISE 2: Student Record Storage")
print("=" * 50)

STUDENT_FILE = "students_solution_test.txt"
if os.path.exists(STUDENT_FILE):
    os.remove(STUDENT_FILE)

add_student(STUDENT_FILE, "Alice", 20, "A", "Delhi")
add_student(STUDENT_FILE, "Bob", 22, "B+", "Mumbai")
add_student(STUDENT_FILE, "Charlie", 21, "A+", "Bangalore")

print("\nAll students:")
for s in get_all_students(STUDENT_FILE):
    print(f"  {s}")

found = find_student(STUDENT_FILE, "alice")
print(f"\nSearch for 'alice': {found}")
print(f"Search for 'unknown': {find_student(STUDENT_FILE, 'unknown')}")
print(f"Total students: {count_students(STUDENT_FILE)}")

os.remove(STUDENT_FILE)
print()


# =============================================================================
# EXERCISE 3: Word Frequency Counter ⭐⭐
# =============================================================================

def word_frequency(filename):
    """
    Count word frequencies in a text file.
    Returns a dictionary of {word: count}.
    """
    freq = {}
    try:
        with open(filename, "r") as f:
            for line in f:
                # Convert to lowercase, split into words
                words = line.lower().strip().split()
                for word in words:
                    # Remove punctuation
                    clean_word = word.strip(".,!?;:'\"()[]{}—-")
                    if clean_word:
                        freq[clean_word] = freq.get(clean_word, 0) + 1
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")
        return {}
    return freq

def display_frequency(freq_dict, top_n=5):
    """Display top N words by frequency with a visual bar chart."""
    if not freq_dict:
        print("  No data to display.")
        return

    # Sort by frequency (highest first)
    sorted_words = sorted(freq_dict.items(), key=lambda x: x[1], reverse=True)

    print(f"  {'Word':<15} {'Count':>5}  Bar")
    print(f"  {'-'*15} {'-----':>5}  ---")

    for word, count in sorted_words[:top_n]:
        bar = "█" * count
        print(f"  {word:<15} {count:>5}  {bar}")

# Test
print("=" * 50)
print("EXERCISE 3: Word Frequency Counter")
print("=" * 50)

with open("sample_text_solution.txt", "w") as f:
    f.write("The quick brown fox jumps over the lazy dog.\n")
    f.write("The dog barked at the fox.\n")
    f.write("The fox ran away from the dog quickly.\n")

freq = word_frequency("sample_text_solution.txt")
display_frequency(freq, top_n=8)

os.remove("sample_text_solution.txt")
print()


# =============================================================================
# EXERCISE 4: Log File Analyzer ⭐⭐⭐
# =============================================================================

def create_sample_log(filename):
    """Create a sample log file with various log levels."""
    log_entries = [
        "2024-01-15 10:30:00 INFO User 'admin' logged in",
        "2024-01-15 10:31:00 INFO Page 'dashboard' loaded",
        "2024-01-15 10:32:00 WARNING Disk space at 85%",
        "2024-01-15 10:33:00 ERROR Database connection timeout",
        "2024-01-15 10:34:00 INFO User 'john' logged in",
        "2024-01-15 10:35:00 INFO File uploaded: report.pdf",
        "2024-01-15 10:36:00 ERROR Permission denied: /etc/config",
        "2024-01-15 10:37:00 WARNING Memory usage at 90%",
        "2024-01-15 10:38:00 INFO User 'admin' logged out",
        "2024-01-15 10:39:00 ERROR Failed to send email notification",
        "2024-01-15 10:40:00 INFO Backup completed successfully",
        "2024-01-15 10:41:00 WARNING CPU temperature high",
    ]

    with open(filename, "w") as f:
        for entry in log_entries:
            f.write(entry + "\n")
    print(f"Sample log created: {filename}")

def analyze_log(filename):
    """
    Analyze a log file and return statistics.
    Returns a dict with counts and error details.
    """
    analysis = {
        "total_entries": 0,
        "info_count": 0,
        "error_count": 0,
        "warning_count": 0,
        "errors": []
    }

    try:
        with open(filename, "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue

                analysis["total_entries"] += 1

                # Split: date time LEVEL message
                parts = line.split(" ", 3)
                if len(parts) >= 4:
                    level = parts[2]
                    message = parts[3]

                    if level == "INFO":
                        analysis["info_count"] += 1
                    elif level == "ERROR":
                        analysis["error_count"] += 1
                        analysis["errors"].append(message)
                    elif level == "WARNING":
                        analysis["warning_count"] += 1
    except FileNotFoundError:
        print(f"Error: Log file '{filename}' not found")

    return analysis

def print_log_report(analysis):
    """Print a formatted log analysis report."""
    print("\n  ╔══════════════════════════════════════╗")
    print("  ║        LOG ANALYSIS REPORT           ║")
    print("  ╚══════════════════════════════════════╝")
    print(f"  Total Entries:  {analysis['total_entries']}")
    print(f"  INFO:           {analysis['info_count']}")
    print(f"  WARNING:        {analysis['warning_count']}")
    print(f"  ERROR:          {analysis['error_count']}")

    if analysis["errors"]:
        print("\n  Error Details:")
        for i, error in enumerate(analysis["errors"], 1):
            print(f"    {i}. {error}")

# Test
print("=" * 50)
print("EXERCISE 4: Log File Analyzer")
print("=" * 50)

LOG_FILE = "app_solution_test.log"
create_sample_log(LOG_FILE)
analysis = analyze_log(LOG_FILE)
print_log_report(analysis)

os.remove(LOG_FILE)
print()


# =============================================================================
# EXERCISE 5: Simple Diary App ⭐⭐⭐
# =============================================================================

def add_entry(diary_file, entry_text):
    """Add a timestamped diary entry."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(diary_file, "a") as f:
        f.write(f"--- {timestamp} ---\n")
        f.write(f"{entry_text}\n")
        f.write("\n")   # Blank line between entries
    print(f"Diary entry added at {timestamp}")

def read_all_entries(diary_file):
    """Read and return all diary entries as a formatted string."""
    try:
        with open(diary_file, "r") as f:
            content = f.read()
        if not content.strip():
            return "No diary entries found."
        return content
    except FileNotFoundError:
        return "No diary entries found."

def search_entries(diary_file, keyword):
    """Search diary entries for a keyword (case-insensitive)."""
    matching_entries = []

    try:
        with open(diary_file, "r") as f:
            content = f.read()
    except FileNotFoundError:
        return []

    # Split content into individual entries
    # Each entry starts with "---" and goes until the next "---"
    entries = content.split("--- ")

    for entry_block in entries:
        if not entry_block.strip():
            continue

        # Reconstruct the entry with "--- " prefix
        full_entry = "--- " + entry_block

        # Check if keyword is in the entry (case-insensitive)
        if keyword.lower() in full_entry.lower():
            matching_entries.append(full_entry.strip())

    return matching_entries

def count_entries(diary_file):
    """Count the number of diary entries."""
    try:
        with open(diary_file, "r") as f:
            content = f.read()
        # Count separator lines that start with "---"
        count = sum(1 for line in content.split("\n") if line.startswith("---"))
        return count
    except FileNotFoundError:
        return 0

# Test
print("=" * 50)
print("EXERCISE 5: Simple Diary App")
print("=" * 50)

DIARY_FILE = "test_diary_solution.txt"
if os.path.exists(DIARY_FILE):
    os.remove(DIARY_FILE)

add_entry(DIARY_FILE, "Today I started learning Python file handling!")
add_entry(DIARY_FILE, "I built a diary app. Python is amazing!")
add_entry(DIARY_FILE, "Practiced error handling and functions today.")

print("\n=== All Entries ===")
print(read_all_entries(DIARY_FILE))

print("=== Search for 'python' ===")
results = search_entries(DIARY_FILE, "python")
for entry in results:
    print(entry)
    print()

print(f"Total entries: {count_entries(DIARY_FILE)}")

os.remove(DIARY_FILE)
print()


# =============================================================================
# BONUS: CSV Student Report Generator ⭐⭐⭐
# =============================================================================

def create_student_csv(filename, students):
    """Write student data to a CSV file."""
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "math", "science", "english"])
        writer.writeheader()
        writer.writerows(students)
    print(f"CSV file created: {filename}")

def read_student_csv(filename):
    """Read student data from a CSV file."""
    students = []
    try:
        with open(filename, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Convert numeric fields to integers
                students.append({
                    "name": row["name"],
                    "math": int(row["math"]),
                    "science": int(row["science"]),
                    "english": int(row["english"])
                })
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")
    return students

def generate_csv_report(filename):
    """Generate a detailed report CSV from student data."""
    students = read_student_csv(filename)

    if not students:
        print("No students to report on.")
        return

    report_filename = "report_" + filename

    with open(report_filename, "w", newline="") as f:
        fieldnames = ["Name", "Math", "Science", "English",
                      "Average", "Best Subject", "Worst Subject"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        for student in students:
            subjects = {
                "Math": student["math"],
                "Science": student["science"],
                "English": student["english"]
            }
            average = round(sum(subjects.values()) / len(subjects), 1)
            best = max(subjects, key=subjects.get)
            worst = min(subjects, key=subjects.get)

            writer.writerow({
                "Name": student["name"],
                "Math": student["math"],
                "Science": student["science"],
                "English": student["english"],
                "Average": average,
                "Best Subject": best,
                "Worst Subject": worst
            })

    print(f"Report generated: {report_filename}")

# Test
print("=" * 50)
print("BONUS: CSV Student Report Generator")
print("=" * 50)

students_data = [
    {"name": "Alice", "math": 85, "science": 90, "english": 78},
    {"name": "Bob", "math": 72, "science": 68, "english": 82},
    {"name": "Charlie", "math": 95, "science": 88, "english": 91},
    {"name": "Diana", "math": 60, "science": 75, "english": 70},
]

CSV_FILE = "students_solution_test.csv"
create_student_csv(CSV_FILE, students_data)

print("\nStudents from CSV:")
for s in read_student_csv(CSV_FILE):
    print(f"  {s}")

generate_csv_report(CSV_FILE)
print("\nReport contents:")
with open("report_" + CSV_FILE, "r") as f:
    print(f.read())

os.remove(CSV_FILE)
os.remove("report_" + CSV_FILE)
