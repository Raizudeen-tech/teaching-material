# Phase 9: Shell Scripting Basics

Welcome to the exciting world of **shell scripting**! Until now, you've been typing
commands one at a time in the terminal. But what if you could write a **list of commands**
in a file and run them all at once? That's exactly what a shell script is — a recipe
card that the computer follows step by step! 🎉

---

## 🎯 What You'll Learn

- Write and execute your first shell script
- Understand the **shebang** (`#!/bin/bash`) and why it matters
- Make scripts executable with `chmod +x`
- Declare and use **variables** (`$VAR`, `${VAR}`)
- Master **quoting** rules (single quotes, double quotes, backticks)
- Read input from the user with `read`
- Use `echo` vs `printf` for output
- Perform **command substitution** with `$(...)` and backticks
- Do **arithmetic** with `$(( ))`, `let`, and `expr`
- Understand **exit codes** and `$?`
- Work with **positional parameters** (`$0`, `$1`, `$#`, `$@`, `$*`)

---

## 📚 Key Concepts

### 1. What Is a Shell Script?

A **shell script** is a plain text file containing a series of commands that the shell
(like Bash) executes in order. Instead of typing commands one by one, you write them
in a file and run the file.

> 💡 **Analogy:** Think of a shell script as a **recipe card** in a kitchen. The chef
> (Bash) reads each instruction (command) in order and performs it. You write the recipe
> once, and the chef can follow it again and again — no need to dictate each step every
> time!

```bash
# A simple script: greet.sh
#!/bin/bash
echo "Hello, welcome to Linux scripting!"
echo "Today is $(date)"
echo "You are logged in as: $(whoami)"
```

### 2. The Shebang (`#!/bin/bash`)

The **shebang** (also called hashbang) is the very first line of a script. It tells the
system **which interpreter** should run this script.

```bash
#!/bin/bash          # Use Bash shell
#!/bin/sh            # Use POSIX shell (more portable)
#!/usr/bin/env bash  # Find bash wherever it's installed (most portable)
```

> 💡 **Analogy:** The shebang is like the **language label** on a recipe card. If the
> recipe is in Hindi, you need someone who reads Hindi. If it's in English, you need an
> English reader. `#!/bin/bash` says "this recipe is in Bash language."

⚠️ **Warning:** Without a shebang, the system may use a different shell, which could
cause your script to behave unexpectedly.

### 3. Making Scripts Executable

After writing a script, you need to give it **execute permission** before you can run it
directly:

```bash
# Step 1: Create the script
nano myscript.sh

# Step 2: Make it executable
chmod +x myscript.sh

# Step 3: Run it
./myscript.sh
```

**Alternative:** You can also run a script without making it executable:
```bash
bash myscript.sh    # Explicitly tell bash to run it
```

| Method | Command | Needs `chmod +x`? |
|--------|---------|-------------------|
| Direct execution | `./myscript.sh` | ✅ Yes |
| Via interpreter | `bash myscript.sh` | ❌ No |
| Source (runs in current shell) | `source myscript.sh` | ❌ No |

### 4. Variables

Variables are **named containers** that store data. In Bash, you declare them without
any keyword — just `NAME=value` (no spaces around `=`!).

> 💡 **Analogy:** Variables are like **labeled boxes** in a warehouse. You write a name
> on the box (variable name), put something inside (value), and later you can find it
> by looking at the label (`$NAME`).

```bash
# Declaring variables (NO spaces around =)
name="Rahul"
age=25
city="Bengaluru"

# ✅ Correct
greeting="Hello"

# ❌ Wrong — spaces cause errors!
greeting = "Hello"    # Error: "greeting: command not found"
```

**Using variables** — prefix with `$` or wrap in `${}`:

```bash
name="Priya"
echo "Hello, $name!"              # Hello, Priya!
echo "Hello, ${name}!"            # Hello, Priya! (same thing)
echo "File: ${name}_report.txt"   # File: Priya_report.txt
# Without braces: $name_report would look for variable "name_report"
```

| Syntax | When to Use |
|--------|------------|
| `$VAR` | Simple usage, no ambiguity |
| `${VAR}` | When variable name is adjacent to other text |
| `${VAR:-default}` | Use "default" if VAR is unset or empty |
| `${#VAR}` | Get length of the variable's value |

### 5. Quoting Rules

Quoting is one of the trickiest parts of Bash. Here's the rule of thumb:

| Quote Type | Syntax | Variables Expand? | Special Chars? | Use When |
|-----------|--------|-------------------|----------------|----------|
| Double quotes | `"..."` | ✅ Yes | Most are literal | You want variable expansion |
| Single quotes | `'...'` | ❌ No | All are literal | You want everything literal |
| Backticks | `` `...` `` | N/A (runs command) | N/A | Command substitution (old style) |
| No quotes | bare word | ✅ Yes | Glob/split active | Simple words without spaces |

```bash
name="Rahul"

echo "Hello, $name"     # Hello, Rahul    (double quotes: variable expands)
echo 'Hello, $name'     # Hello, $name    (single quotes: literal text)
echo "Price: ₹500"      # Price: ₹500     (special chars are fine in double quotes)
echo "She said \"hi\""  # She said "hi"   (escape quotes with \)
```

### 6. Reading User Input

The `read` command pauses the script and waits for the user to type something:

```bash
# Basic read
echo "What is your name?"
read name
echo "Hello, $name!"

# Read with prompt (-p)
read -p "Enter your age: " age
echo "You are $age years old."

# Silent read for passwords (-s)
read -sp "Enter password: " password
echo    # Print a newline after silent input
echo "Password received (${#password} characters)."

# Read with timeout (-t seconds)
read -t 5 -p "Quick! Enter a number: " num
```

### 7. `echo` vs `printf`

Both display output, but they work differently:

```bash
# echo — simple, adds newline automatically
echo "Hello, World!"
echo -n "No newline here"    # -n suppresses the trailing newline
echo -e "Tab:\there\nNew line"  # -e enables escape sequences

# printf — more control, no auto-newline, supports formatting
printf "Name: %s, Age: %d\n" "Priya" 25
printf "Price: ₹%.2f\n" 499.5
printf "%-15s %5d\n" "Apples" 50
printf "%-15s %5d\n" "Mangoes" 120
```

| Feature | `echo` | `printf` |
|---------|--------|----------|
| Auto newline | ✅ Yes | ❌ No (add `\n`) |
| Format specifiers | ❌ No | ✅ Yes (`%s`, `%d`, `%f`) |
| Portability | Varies by system | Consistent everywhere |
| Best for | Quick output | Formatted/aligned output |

### 8. Command Substitution

**Command substitution** runs a command and captures its output as a string:

```bash
# Modern syntax (recommended) — $( )
today=$(date +%Y-%m-%d)
echo "Today is $today"

user_count=$(who | wc -l)
echo "Users logged in: $user_count"

# Old syntax (avoid) — backticks
today=`date +%Y-%m-%d`    # Same thing, but harder to read and nest
```

> 💡 **Tip:** Always prefer `$(...)` over backticks. Backticks can't be nested easily,
> and they're harder to read. Think of `$(...)` as the **modern, cleaner** way.

### 9. Arithmetic

Bash handles **integer arithmetic** (no decimals!) using several methods:

```bash
# Method 1: $(( )) — most common and recommended
result=$((5 + 3))
echo "5 + 3 = $result"         # 8

a=10; b=3
echo "Sum: $((a + b))"         # 13
echo "Product: $((a * b))"     # 30
echo "Division: $((a / b))"    # 3 (integer division!)
echo "Remainder: $((a % b))"   # 1
echo "Power: $((2 ** 10))"     # 1024

# Method 2: let
let "x = 5 + 3"
let "x += 2"
echo "x = $x"                  # 10

# Method 3: expr (old-style, external command)
result=$(expr 5 + 3)           # Note: spaces are required!
echo "expr result: $result"    # 8
```

⚠️ **Warning:** Bash arithmetic only handles **integers**. For decimal math, use `bc`:
```bash
echo "scale=2; 10 / 3" | bc    # 3.33
```

### 10. Exit Codes and `$?`

Every command returns an **exit code** (0–255). `0` means success, anything else means
failure. You check the last command's exit code with `$?`:

```bash
ls /home
echo "Exit code: $?"    # 0 (success)

ls /nonexistent_folder
echo "Exit code: $?"    # 2 (failure — folder doesn't exist)
```

| Exit Code | Meaning |
|-----------|---------|
| `0` | Success |
| `1` | General error |
| `2` | Misuse of command |
| `126` | Permission denied (not executable) |
| `127` | Command not found |
| `130` | Killed by Ctrl+C |

You can set your own exit code with `exit`:
```bash
#!/bin/bash
# In a script:
exit 0    # Success
exit 1    # Failure
```

### 11. Positional Parameters

When you run a script with arguments, Bash stores them in special variables:

```bash
# If you run: ./greet.sh Rahul Bengaluru
# Then inside the script:
echo "Script name: $0"        # ./greet.sh
echo "First argument: $1"     # Rahul
echo "Second argument: $2"    # Bengaluru
echo "Number of args: $#"     # 2
echo "All args (separate): $@"  # Rahul Bengaluru
echo "All args (single): $*"   # Rahul Bengaluru
```

| Variable | Meaning |
|----------|---------|
| `$0` | Name of the script |
| `$1`, `$2`, ... | First, second, ... argument |
| `$#` | Number of arguments |
| `$@` | All arguments (each as separate word) |
| `$*` | All arguments (as single string) |
| `$$` | Process ID of the script |
| `$!` | PID of last background command |

> 💡 **Key difference:** `"$@"` preserves each argument as a separate word (use this!),
> while `"$*"` joins them all into one string.

---

## 🧠 Key Terminology

| Term | Definition |
|------|-----------|
| **Shell Script** | A text file containing a sequence of shell commands |
| **Shebang** | `#!` at the start of a script, specifying the interpreter |
| **Variable** | A named container that stores a value |
| **Command Substitution** | Capturing a command's output into a variable using `$()` |
| **Exit Code** | A number (0–255) returned by a command indicating success or failure |
| **Positional Parameter** | Special variables (`$1`, `$2`, etc.) holding script arguments |
| **Quoting** | Using `"` or `'` to control how the shell interprets characters |

---

## 💡 Practice Tips

1. **Always start with `#!/bin/bash`** — make it a habit, even for quick scripts.
2. **Use `${VAR}` with braces** when in doubt — it's never wrong and avoids ambiguity.
3. **Double-quote your variables** — `"$var"` prevents word splitting and glob issues.
4. **Test exit codes** — after every important command, check `$?` or use `&&`/`||`.
5. **Use `$(...)` not backticks** — modern, readable, and nestable.
6. **Start small** — write a 3-line script, test it, then add more. Don't write 50 lines and hope it works!
7. **Add comments liberally** — your future self will thank you.
8. **Use `bash -x script.sh`** to debug — it shows each command before executing it.

---

## 📝 What's Next?

After completing this phase, you should be able to:
- ✅ Write and run a basic shell script
- ✅ Use variables, quoting, and command substitution correctly
- ✅ Read user input and display formatted output
- ✅ Perform arithmetic operations
- ✅ Understand exit codes and positional parameters

Move on to **Phase 10: Shell Scripting — Control Flow** when you're comfortable with these concepts!
