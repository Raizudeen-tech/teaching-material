# Phase 7: Finding & Searching

Welcome to Phase 7! In Linux, you will often find yourself looking for a specific file you misplaced, or searching for a specific word buried deep within hundreds of text files. In this phase, we'll master the art of searching.

---

## 🎯 What You'll Learn

- Finding files by name, type, and size
- Searching *inside* files for specific text
- Using basic regular expressions (Regex) to make powerful searches
- Finding where commands are located on your system

---

## 📚 Key Concepts

### 1. Finding Files (`find`)

The `find` command searches your filesystem for files and directories that match specific criteria.

> 💡 **Analogy:** `find` is like searching every room, drawer, and closet in a house to find your missing keys based on their physical characteristics (size, shape, name).

```bash
# Find a file by exact name in the current directory (.)
find . -name "report.txt"

# Find a file ignoring case (matches Report.txt, REPORT.TXT)
find . -iname "report.txt"

# Find using wildcards (quotes are important here!)
find . -name "*.jpg"

# Find only Directories (-type d) or Files (-type f)
find . -type d -name "backups"

# Find files larger than 50 Megabytes
find . -size +50M
```

### 2. Searching Inside Files (`grep`)

While `find` looks at the *outside* of a file (its name and size), `grep` (Global Regular Expression Print) looks at the *inside* of a file. It searches for text patterns.

> 💡 **Analogy:** `grep` is like using `Ctrl+F` (or `Cmd+F`) in a web browser or Word document, but infinitely more powerful.

```bash
# Search for the word "error" in a file
grep "error" syslog.log

# Search ignoring case (-i)
grep -i "error" syslog.log

# Show the line numbers (-n)
grep -n "error" syslog.log

# Show lines that DO NOT contain the word (-v for invert)
grep -v "success" syslog.log

# Search recursively through ALL files in a directory (-r)
grep -r "password" /etc/
```

### 3. Introduction to Regular Expressions (Regex)

Regular Expressions (Regex) are a sequence of characters that define a search pattern. They make `grep` incredibly powerful. (Note: use `grep -E` or `egrep` for extended regex).

- `^` : Matches the beginning of a line
- `$` : Matches the end of a line
- `.` : Matches ANY single character
- `.*` : Matches zero or more of ANY character (wildcard in regex)

```bash
# Find lines that START with "Rahul"
grep "^Rahul" users.txt

# Find lines that END with "Admin"
grep "Admin$" users.txt

# Find a 3-letter word starting with 'c' and ending with 't' (cat, cot, cut)
grep -w "c.t" words.txt
```

### 4. Finding Commands (`which`, `locate`)

How does Linux know where the `ls` command is when you type it? You can find out!

```bash
# Tells you exactly which file will be executed when you type a command
which python3

# Tells you if a command is built-in to the shell or an external file
type cd

# Search a pre-built database for files instantly (much faster than 'find')
# Note: Requires the 'mlocate' package and regular database updates (updatedb)
locate my_resume.pdf
```

---

## 🧠 Key Terminology

| Term | Definition |
|------|-----------|
| **Pattern** | The specific text or regex you are searching for. |
| **Recursive Search** | Searching through a directory and all its subdirectories automatically. |
| **Regular Expression** | A special text string for describing a search pattern. |

---

## 💡 Practice Tips

1. **Quote your `find` patterns:** Always put quotes around the name when using wildcards with `find` (e.g., `find . -name "*.txt"`). If you forget the quotes, the shell expands the wildcard before `find` even runs, which causes weird errors!
2. **Combine `find` and `grep`:** You can pipe them! `find . -name "*.log" | xargs grep "error"` is a classic sysadmin trick.
3. **Start small with Regex:** Regular expressions can look like absolute gibberish. Learn `^` and `$` first, then slowly add more.

---

## 📝 What's Next?

After completing this phase, you should be able to:
- ✅ Locate files anywhere on your system by name or size
- ✅ Extract specific lines of text from files using `grep`
- ✅ Perform case-insensitive and inverted searches
- ✅ Use basic regular expressions
- ✅ Find where your system commands are located

Move on to **Phase 8: Process Management** when you're comfortable with these concepts!
