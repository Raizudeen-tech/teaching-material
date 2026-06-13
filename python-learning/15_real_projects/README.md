# Phase 15: Real Projects

---

## What You'll Learn

This is where everything comes together. In this phase, you'll build **7 complete, real-world Python projects** from scratch. Each project combines concepts from all previous phases — variables, loops, functions, file I/O, OOP, and intermediate Python.

Building real projects is the **single most important step** in becoming a programmer. Reading and exercises teach you the pieces; projects teach you how to assemble them into something useful.

---

## Key Concepts Applied

Every project in this phase exercises multiple skills:

| Concept | Projects That Use It |
|---------|---------------------|
| Variables & Data Types | All projects |
| Loops & Conditionals | All projects |
| Functions | All projects |
| File I/O | Todo List, Expense Tracker, Contact Book |
| OOP (Classes) | All projects (using classes for organization) |
| Lists & Dictionaries | All projects |
| String Formatting | Calculator, Password Generator, Expense Tracker |
| Error Handling | All projects |
| List Comprehensions | Expense Tracker, File Organizer |
| User Input & Validation | All projects |

---

## The Projects

### 1. 📱 Calculator (`calculator/`)

A full-featured calculator with operation history.

**Features to implement:**
- Basic operations: add, subtract, multiply, divide
- Handle division by zero
- Keep a history of all calculations
- View history, clear history
- Continue calculating with the previous result
- Menu-driven interface

**Skills practiced:** Functions, loops, lists, error handling, string formatting

---

### 2. ✅ Todo List (`todo_list/`)

A command-line to-do list app that saves tasks to a file.

**Features to implement:**
- Add a task with a title and optional priority (high/medium/low)
- View all tasks (with numbering)
- Mark a task as complete
- Delete a task
- Save tasks to a JSON file
- Load tasks when the app starts
- Filter by status (completed/pending) or priority

**Skills practiced:** File I/O, JSON, lists, dictionaries, OOP, user input

---

### 3. 🔐 Password Generator (`password_generator/`)

A customizable password generator with strength analysis.

**Features to implement:**
- Generate passwords of custom length
- Options to include/exclude: uppercase, lowercase, digits, special characters
- Generate multiple passwords at once
- Rate password strength (weak/medium/strong/very strong)
- Copy password to clipboard (optional, if `pyperclip` is available)
- Ensure at least one character from each selected category

**Skills practiced:** String manipulation, random module, functions, user input

---

### 4. 💰 Expense Tracker (`expense_tracker/`)

Track daily expenses with categories and reporting.

**Features to implement:**
- Add an expense with amount, category, description, and date
- View all expenses or filter by category/date range
- Generate summary reports (total by category, monthly totals)
- Save/load expenses from a CSV or JSON file
- Budget tracking (set a monthly budget, warn when approaching limit)
- Show spending trends

**Skills practiced:** File I/O, datetime, dictionaries, OOP, list comprehensions, data aggregation

---

### 5. 🧠 Quiz App (`quiz_app/`)

A multiple-choice quiz application with score tracking.

**Features to implement:**
- Store questions with 4 options and a correct answer
- Randomize question order
- Track score in real-time
- Show correct answer when the user gets it wrong
- Display final score with percentage
- Multiple quiz categories
- High score tracking (saved to file)

**Skills practiced:** Lists, dictionaries, random, file I/O, loops, string formatting

---

### 6. 📇 Contact Book (`contact_book/`)

A full CRUD (Create, Read, Update, Delete) contact management system.

**Features to implement:**
- Add a contact (name, phone, email, address)
- View all contacts (formatted table)
- Search contacts by name, phone, or email
- Update a contact's information
- Delete a contact
- Save/load from a JSON file
- Import/export contacts

**Skills practiced:** OOP, file I/O, JSON, CRUD operations, search algorithms, string formatting

---

### 7. 📁 File Organizer (`file_organizer/`)

A script that organizes files in a directory by their extension.

**Features to implement:**
- Scan a directory for all files
- Group files by extension
- Create folders for each file type (Images, Documents, Videos, etc.)
- Move files into the appropriate folders
- Handle duplicate filenames
- Provide a dry-run mode (show what would happen without moving files)
- Generate a report of changes

**Skills practiced:** `os` and `shutil` modules, file system operations, dictionaries, string manipulation

---

## How to Approach Each Project

### Step 1: Understand the Requirements
Read the project's `README.md` carefully. Understand what the app should do before writing any code.

### Step 2: Plan Your Design
Before coding, think about:
- What data structures do I need? (lists, dicts, classes)
- What functions should I write?
- How will the user interact with the app?
- Do I need to save/load data?

### Step 3: Start with the Skeleton
Open `starter.py` — it has function stubs and comments guiding you. Fill in one function at a time.

### Step 4: Build Incrementally
Don't try to build everything at once:
1. Get the basic functionality working first
2. Add features one at a time
3. Test after each addition

### Step 5: Compare with the Solution
After completing your version, look at `solution.py` for comparison. Note:
- There's no single "right" answer
- The solution shows ONE way to do it
- Focus on learning patterns and techniques you hadn't thought of

---

## Practice Tips

1. **Type the code yourself** — Don't copy-paste. Typing builds muscle memory and forces you to think about each line.
2. **Break when stuck, not when frustrated** — Take a walk, then come back with fresh eyes.
3. **Google is your friend** — Professional developers search for things constantly. It's a skill, not a weakness.
4. **Make it work, then make it good** — Get ugly code working first, then refactor.
5. **Add your own features** — Once you complete a project, add features that aren't in the requirements. This is where real learning happens.
6. **Show your projects** — Share them on GitHub. They're the beginning of your portfolio.

---

## Project Difficulty Ranking

| # | Project | Difficulty | Estimated Time |
|---|---------|-----------|----------------|
| 1 | Calculator | ⭐ Easy | 1-2 hours |
| 2 | Password Generator | ⭐ Easy | 1-2 hours |
| 3 | Quiz App | ⭐⭐ Medium | 2-3 hours |
| 4 | Todo List | ⭐⭐ Medium | 2-4 hours |
| 5 | Contact Book | ⭐⭐ Medium | 3-4 hours |
| 6 | Expense Tracker | ⭐⭐⭐ Hard | 4-6 hours |
| 7 | File Organizer | ⭐⭐⭐ Hard | 3-5 hours |

Start with the easy ones to build confidence, then tackle the harder ones.

---

## Next Steps

After completing these projects, you'll have a solid portfolio of Python applications and be ready for Phase 16 (Python for Real Work), where you'll explore specialized career paths like web development, data analysis, automation, and AI/ML.
