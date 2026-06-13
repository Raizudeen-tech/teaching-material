"""
Phase 11: File Handling — Exercises
=====================================
Practice reading from and writing to files in Python.
Complete each exercise by writing your code where indicated.

NOTE: These exercises create real files. Make sure you're in a directory
where you have write permissions.

Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Hard
"""

import os


# =============================================================================
# EXERCISE 1: Notes App ⭐
# =============================================================================
# Create a simple notes app with these functions:
#
# a) create_note(filename, content):
#    - Creates a new file with the given content (mode "w")
#    - Prints "Note created: {filename}"
#
# b) read_note(filename):
#    - Reads and returns the content of the file
#    - Returns "Error: Note '{filename}' not found" if file doesn't exist
#
# c) append_note(filename, content):
#    - Appends content to an existing file (mode "a")
#    - Adds a newline before the content
#    - Prints "Note updated: {filename}"
#
# Test:
#   create_note("my_note.txt", "This is my first note.")
#   print(read_note("my_note.txt"))
#   append_note("my_note.txt", "Adding more thoughts.")
#   print(read_note("my_note.txt"))
#   print(read_note("nonexistent.txt"))
#
# Hint: Use try/except for FileNotFoundError in read_note
# Hint: Always use 'with open(...)' for file operations

def create_note(filename, content):
    pass  # Your code here

def read_note(filename):
    pass  # Your code here

def append_note(filename, content):
    pass  # Your code here


# Uncomment to test:
# create_note("my_note.txt", "This is my first note.")
# print(read_note("my_note.txt"))
# append_note("my_note.txt", "Adding more thoughts.")
# print(read_note("my_note.txt"))
# print(read_note("nonexistent.txt"))
# os.remove("my_note.txt")  # Cleanup


# =============================================================================
# EXERCISE 2: Student Record Storage ⭐⭐
# =============================================================================
# Build a student record system using a text file.
# Each line in the file stores one student in the format:
#   name,age,grade,city
#
# Write the following functions:
#
# a) add_student(filename, name, age, grade, city):
#    - Appends a student record to the file
#    - Format: "name,age,grade,city\n"
#
# b) get_all_students(filename):
#    - Reads the file and returns a list of dictionaries
#    - Each dict: {"name": ..., "age": ..., "grade": ..., "city": ...}
#    - Returns empty list if file doesn't exist
#
# c) find_student(filename, name):
#    - Searches for a student by name (case-insensitive)
#    - Returns the student dict if found, None if not found
#
# d) count_students(filename):
#    - Returns the number of students in the file
#    - Returns 0 if file doesn't exist
#
# Test:
#   add_student("students.txt", "Alice", 20, "A", "Delhi")
#   add_student("students.txt", "Bob", 22, "B+", "Mumbai")
#   students = get_all_students("students.txt")
#   found = find_student("students.txt", "alice")
#   count = count_students("students.txt")
#
# Hint: Use str.split(",") to parse each line
# Hint: Use str.lower() for case-insensitive comparison

def add_student(filename, name, age, grade, city):
    pass  # Your code here

def get_all_students(filename):
    pass  # Your code here

def find_student(filename, name):
    pass  # Your code here

def count_students(filename):
    pass  # Your code here


# Uncomment to test:
# STUDENT_FILE = "students_test.txt"
# # Remove if exists for a clean test
# if os.path.exists(STUDENT_FILE):
#     os.remove(STUDENT_FILE)
#
# add_student(STUDENT_FILE, "Alice", 20, "A", "Delhi")
# add_student(STUDENT_FILE, "Bob", 22, "B+", "Mumbai")
# add_student(STUDENT_FILE, "Charlie", 21, "A+", "Bangalore")
#
# print("All students:")
# for s in get_all_students(STUDENT_FILE):
#     print(f"  {s}")
#
# found = find_student(STUDENT_FILE, "alice")
# print(f"\nSearch for 'alice': {found}")
#
# print(f"Total students: {count_students(STUDENT_FILE)}")
#
# os.remove(STUDENT_FILE)  # Cleanup


# =============================================================================
# EXERCISE 3: Word Frequency Counter ⭐⭐
# =============================================================================
# Write a function called word_frequency(filename) that:
#   - Reads a text file
#   - Counts how many times each word appears (case-insensitive)
#   - Removes basic punctuation: . , ! ? ; : ' "
#   - Returns a dictionary of {word: count}
#   - Prints the top 5 most frequent words
#
# Also write display_frequency(freq_dict, top_n=5) that:
#   - Takes a frequency dictionary
#   - Prints the top N words sorted by frequency (highest first)
#   - Format: "word: count ████" (using █ blocks for visual bar)
#
# Test: Create a sample text file, then analyze it.
#
# Hint: Use str.lower() and str.strip(".,!?;:'\"") to clean words
# Hint: Use sorted() with key=lambda to sort by frequency
# Hint: Use dict.get(key, 0) to count occurrences

def word_frequency(filename):
    pass  # Your code here

def display_frequency(freq_dict, top_n=5):
    pass  # Your code here


# Uncomment to test:
# # Create a sample file
# with open("sample_text.txt", "w") as f:
#     f.write("The quick brown fox jumps over the lazy dog.\n")
#     f.write("The dog barked at the fox.\n")
#     f.write("The fox ran away from the dog quickly.\n")
#
# freq = word_frequency("sample_text.txt")
# print("Word frequencies:")
# display_frequency(freq, top_n=8)
#
# os.remove("sample_text.txt")  # Cleanup


# =============================================================================
# EXERCISE 4: Log File Analyzer ⭐⭐⭐
# =============================================================================
# Write a log file analyzer with these functions:
#
# a) create_sample_log(filename):
#    - Creates a sample log file with entries like:
#      "2024-01-15 10:30:00 INFO User logged in"
#      "2024-01-15 10:31:00 ERROR Database connection failed"
#      "2024-01-15 10:32:00 WARNING Disk space low"
#    - Create at least 10 log entries with a mix of INFO, ERROR, WARNING
#
# b) analyze_log(filename):
#    - Reads the log file
#    - Returns a dictionary with:
#      * "total_entries": total number of log entries
#      * "info_count": number of INFO entries
#      * "error_count": number of ERROR entries
#      * "warning_count": number of WARNING entries
#      * "errors": list of error messages (just the message part)
#
# c) print_log_report(analysis):
#    - Takes the analysis dictionary and prints a formatted report
#
# Hint: Use str.split(" ", 3) to split into [date, time, level, message]
# Hint: Check if "ERROR" is in the line to count errors

def create_sample_log(filename):
    pass  # Your code here

def analyze_log(filename):
    pass  # Your code here

def print_log_report(analysis):
    pass  # Your code here


# Uncomment to test:
# LOG_FILE = "app_test.log"
# create_sample_log(LOG_FILE)
# analysis = analyze_log(LOG_FILE)
# print_log_report(analysis)
# os.remove(LOG_FILE)  # Cleanup


# =============================================================================
# EXERCISE 5: Simple Diary App ⭐⭐⭐
# =============================================================================
# Create a diary app with these functions:
#
# a) add_entry(diary_file, entry_text):
#    - Adds a diary entry with the current date and time
#    - Format in file:
#      --- 2024-01-15 14:30:00 ---
#      Entry text goes here
#      (blank line)
#    - Use datetime.now() for the timestamp
#
# b) read_all_entries(diary_file):
#    - Reads and returns all diary entries as a formatted string
#    - Returns "No diary entries found." if file doesn't exist
#
# c) search_entries(diary_file, keyword):
#    - Searches diary entries for a keyword (case-insensitive)
#    - Returns a list of matching entries (each entry includes its date)
#
# d) count_entries(diary_file):
#    - Returns the total number of diary entries
#    - Hint: Count the number of "---" separator lines / 1 per entry
#
# Hint: Use from datetime import datetime
# Hint: Use datetime.now().strftime("%Y-%m-%d %H:%M:%S") for formatting
# Hint: An entry block starts with "---" and ends before the next "---"

from datetime import datetime

def add_entry(diary_file, entry_text):
    pass  # Your code here

def read_all_entries(diary_file):
    pass  # Your code here

def search_entries(diary_file, keyword):
    pass  # Your code here

def count_entries(diary_file):
    pass  # Your code here


# Uncomment to test:
# DIARY_FILE = "test_diary.txt"
# if os.path.exists(DIARY_FILE):
#     os.remove(DIARY_FILE)
#
# add_entry(DIARY_FILE, "Today I started learning Python file handling!")
# add_entry(DIARY_FILE, "I built a diary app. Python is amazing!")
# add_entry(DIARY_FILE, "Practiced error handling and functions today.")
#
# print("=== All Entries ===")
# print(read_all_entries(DIARY_FILE))
#
# print("=== Search for 'python' ===")
# results = search_entries(DIARY_FILE, "python")
# for entry in results:
#     print(entry)
#
# print(f"\nTotal entries: {count_entries(DIARY_FILE)}")
#
# os.remove(DIARY_FILE)  # Cleanup


# =============================================================================
# BONUS: CSV Student Report Generator ⭐⭐⭐
# =============================================================================
# Write functions to work with CSV files:
#
# a) create_student_csv(filename, students):
#    - Takes a list of student dicts: [{"name": "Alice", "math": 85, "science": 90, "english": 78}]
#    - Writes them to a CSV file with headers: Name,Math,Science,English
#
# b) read_student_csv(filename):
#    - Reads the CSV and returns a list of student dicts
#
# c) generate_csv_report(filename):
#    - Reads the CSV
#    - For each student, calculates: average, highest subject, lowest subject
#    - Writes a new CSV file called "report_" + filename with columns:
#      Name, Math, Science, English, Average, Best Subject, Worst Subject
#
# Hint: Use the csv module (import csv)
# Hint: Use csv.DictWriter and csv.DictReader

import csv

def create_student_csv(filename, students):
    pass  # Your code here

def read_student_csv(filename):
    pass  # Your code here

def generate_csv_report(filename):
    pass  # Your code here


# Uncomment to test:
# students_data = [
#     {"name": "Alice", "math": 85, "science": 90, "english": 78},
#     {"name": "Bob", "math": 72, "science": 68, "english": 82},
#     {"name": "Charlie", "math": 95, "science": 88, "english": 91},
#     {"name": "Diana", "math": 60, "science": 75, "english": 70},
# ]
#
# CSV_FILE = "students_test.csv"
# create_student_csv(CSV_FILE, students_data)
# print("Students from CSV:")
# for s in read_student_csv(CSV_FILE):
#     print(f"  {s}")
#
# generate_csv_report(CSV_FILE)
# print("\nReport generated: report_" + CSV_FILE)
# with open("report_" + CSV_FILE, "r") as f:
#     print(f.read())
#
# os.remove(CSV_FILE)
# os.remove("report_" + CSV_FILE)
