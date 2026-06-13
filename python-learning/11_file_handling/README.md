# Phase 11: File Handling

## What You'll Learn

Programs need to store data permanently — not just in memory that disappears when the program ends. In this phase, you'll learn how to read from and write to files. You'll learn:

- How to open files with different modes (`r`, `w`, `a`, `r+`)
- Reading files: `read()`, `readline()`, `readlines()`
- Writing files: `write()`, `writelines()`
- Using the context manager (`with` statement) for safe file handling
- Working with file paths
- Basic CSV file operations

---

## Key Concepts

### 1. Why File Handling?

Think of your program's variables like a **whiteboard** — you can write on it while working, but it gets erased when you leave. Files are like **notebooks** — whatever you write in them stays even after you close the notebook and come back later.

**Common uses:**
- Saving user data (settings, preferences, high scores)
- Logging application events
- Reading configuration files
- Processing data files (CSV, text)
- Creating reports

### 2. Opening Files with `open()`

The `open()` function is your gateway to files:

```python
file = open("filename.txt", "mode")
# ... do stuff with the file ...
file.close()  # Always close when done!
```

### 3. File Modes

| Mode | Name | Description | Creates file? | Overwrites? |
|------|------|-------------|:---:|:---:|
| `"r"` | Read | Read only (default) | ❌ Error if not found | — |
| `"w"` | Write | Write only | ✅ Yes | ✅ Yes — erases existing! |
| `"a"` | Append | Add to end | ✅ Yes | ❌ No — adds to end |
| `"r+"` | Read+Write | Both read and write | ❌ Error if not found | Depends on position |
| `"x"` | Exclusive Create | Create new file | ✅ Yes | ❌ Error if exists |

**Analogy:**
- `"r"` = Opening a book to **read** — you can look but not change anything
- `"w"` = Getting a **brand new blank notebook** — anything old is thrown away
- `"a"` = Opening your **diary** to the last page — you add new entries at the end
- `"r+"` = Using a **pencil on a document** — you can read and also edit

### 4. Reading Files

Three ways to read file content:

```python
# Method 1: read() — reads the ENTIRE file as one string
content = file.read()

# Method 2: readline() — reads ONE line at a time
line = file.readline()

# Method 3: readlines() — reads ALL lines into a list
lines = file.readlines()  # Returns ['line1\n', 'line2\n', 'line3\n']
```

You can also iterate over a file directly:
```python
for line in file:
    print(line.strip())  # .strip() removes the \n at the end
```

### 5. Writing Files

Two ways to write to files:

```python
# Method 1: write() — writes a single string
file.write("Hello, World!\n")  # \n adds a new line

# Method 2: writelines() — writes a list of strings
file.writelines(["Line 1\n", "Line 2\n", "Line 3\n"])
```

> ⚠️ **Important:** `write()` and `writelines()` do NOT automatically add newlines. You must include `\n` yourself.

### 6. The Context Manager (`with` statement) ⭐ IMPORTANT

The `with` statement is the **recommended** way to work with files. It automatically closes the file when you're done, even if an error occurs.

```python
# ✅ Best practice — file is automatically closed
with open("data.txt", "r") as file:
    content = file.read()
    print(content)
# File is automatically closed here — no need to call file.close()

# ❌ Old way — you must remember to close
file = open("data.txt", "r")
content = file.read()
file.close()  # Easy to forget, especially with errors!
```

**Analogy:** `with` is like a **self-closing door**. You walk in (open the file), do your work, and when you walk out (exit the `with` block), the door closes automatically behind you.

### 7. Working with File Paths

```python
import os

# Get current working directory
print(os.getcwd())

# Join path components (platform-independent)
path = os.path.join("folder", "subfolder", "file.txt")

# Check if file exists
if os.path.exists("data.txt"):
    print("File exists!")

# Check if path is a file or directory
os.path.isfile("data.txt")   # True if it's a file
os.path.isdir("folder")      # True if it's a directory

# Get file name and extension
name = os.path.basename("/path/to/file.txt")  # "file.txt"
ext = os.path.splitext("file.txt")             # ("file", ".txt")
```

### 8. CSV Files Basics

CSV (Comma-Separated Values) files are a common format for storing tabular data:

```
Name,Age,City
Alice,25,Delhi
Bob,30,Mumbai
```

Python's `csv` module makes reading and writing CSV files easy:

```python
import csv

# Writing CSV
with open("data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Age", "City"])  # Header
    writer.writerow(["Alice", 25, "Delhi"])

# Reading CSV
with open("data.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)  # Each row is a list
```

---

## Important Notes

### Newlines
- **Windows** uses `\r\n` for newlines
- **Linux/Mac** uses `\n`
- Python handles this automatically in text mode, but be aware when working cross-platform

### Encoding
- Default encoding varies by OS
- For safety, specify encoding explicitly: `open("file.txt", "r", encoding="utf-8")`

### File Cursor Position
- When you read a file, the cursor moves to the end
- To read again, use `file.seek(0)` to go back to the beginning
- `file.tell()` shows the current cursor position

---

## Common Mistakes to Avoid

| Mistake | Problem | Fix |
|---------|---------|-----|
| Not closing files | Resource leak, data loss | Use `with` statement |
| Using `"w"` when you mean `"a"` | Existing data is erased! | Double-check your mode |
| Forgetting `\n` in write | Everything on one line | Add `\n` at end of each line |
| Not using `encoding="utf-8"` | Special characters break | Specify encoding |
| Reading a file twice without seek | Second read returns empty | Use `file.seek(0)` |

---

## Practice Tips

1. **Always use `with`**: Never manually open and close files. The `with` statement is safer and cleaner
2. **Start with text files**: Master `.txt` files before moving to CSV or JSON
3. **Print file content**: When debugging, always print what you read to see exactly what's in the file
4. **Use `.strip()`**: When reading lines, always strip whitespace to avoid `\n` issues
5. **Be careful with `"w"` mode**: It erases everything! Use `"a"` to append instead
6. **Handle `FileNotFoundError`**: Always wrap file operations in try/except
7. **Create test files**: Write small test files by hand to practice reading them
8. **Check if file exists**: Use `os.path.exists()` before trying to read

---

## Quick Reference

```python
# Write to a file
with open("file.txt", "w") as f:
    f.write("Hello!\n")

# Read entire file
with open("file.txt", "r") as f:
    content = f.read()

# Read line by line
with open("file.txt", "r") as f:
    for line in f:
        print(line.strip())

# Append to a file
with open("file.txt", "a") as f:
    f.write("New line!\n")

# Read all lines as a list
with open("file.txt", "r") as f:
    lines = f.readlines()

# CSV reading
import csv
with open("data.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)
```
