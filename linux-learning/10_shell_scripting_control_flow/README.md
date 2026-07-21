# Phase 10: Shell Scripting — Control Flow

Welcome back, script writer! 🎉 In Phase 9, you learned to write basic scripts with
variables and arithmetic. Now it's time to make your scripts **smart** — scripts that
can make decisions, repeat tasks, and organize code into reusable functions. This is
where your scripts go from "a list of commands" to "real programs"!

---

## 🎯 What You'll Learn

- Make decisions with `if/elif/else` statements
- Understand `test`, `[ ]`, and `[[ ]]` for conditions
- Compare strings and numbers
- Test file properties (`-f`, `-d`, `-e`, `-r`, `-w`, `-x`)
- Use logical operators (`-a`, `-o`, `!`, `&&`, `||`)
- Loop with `for`, `while`, and `until`
- Use `case` statements for multi-way branching
- Control loops with `break` and `continue`
- Write and call **functions** with local variables and return values
- Work with **arrays** (declaring, accessing, iterating)

---

## 📚 Key Concepts

### 1. The `if` Statement

The `if` statement checks a condition and runs code only if the condition is true.

> 💡 **Analogy:** Think of `if/else` as a **traffic signal**. Red light (condition false)
> means stop and take the `else` path. Green light (condition true) means go through
> the `if` path. Yellow light (`elif`) gives you another option to check!

```bash
age=20
if [ "$age" -ge 18 ]; then
    echo "You can vote!"
else
    echo "Too young to vote."
fi
```

**Important syntax rules:**
- Spaces inside `[ ]` are **mandatory**: `[ "$a" -eq 5 ]` ✅, `["$a" -eq 5]` ❌
- The `then` keyword must be on the next line OR after a semicolon
- Always close with `fi` (which is `if` backwards!)

### 2. `test`, `[ ]`, and `[[ ]]`

These are three ways to write conditions:

```bash
# These three are equivalent:
test "$name" = "Rahul"
[ "$name" = "Rahul" ]
[[ "$name" = "Rahul" ]]
```

| Feature | `[ ]` (test) | `[[ ]]` (Bash) |
|---------|-------------|----------------|
| POSIX compatible | ✅ Yes | ❌ Bash only |
| Pattern matching | ❌ No | ✅ `[[ $x == *.txt ]]` |
| Regex matching | ❌ No | ✅ `[[ $x =~ ^[0-9]+$ ]]` |
| Word splitting issues | ⚠️ Quote vars! | ✅ No splitting |
| Logical operators | `-a`, `-o` | `&&`, `\|\|` |

> 💡 **Tip:** Use `[[ ]]` in Bash scripts — it's safer and more powerful. Use `[ ]`
> only when writing portable POSIX scripts.

### 3. String Comparisons

```bash
name="Priya"

[[ "$name" = "Priya" ]]     # Equal
[[ "$name" != "Rahul" ]]    # Not equal
[[ -z "$name" ]]            # True if string is EMPTY (zero length)
[[ -n "$name" ]]            # True if string is NOT empty
```

| Operator | Meaning | Example |
|----------|---------|---------|
| `=` or `==` | Equal | `[ "$a" = "$b" ]` |
| `!=` | Not equal | `[ "$a" != "$b" ]` |
| `-z` | Empty string | `[ -z "$a" ]` |
| `-n` | Non-empty string | `[ -n "$a" ]` |
| `<` | Less than (alphabetical) | `[[ "$a" < "$b" ]]` |
| `>` | Greater than (alphabetical) | `[[ "$a" > "$b" ]]` |

### 4. Numeric Comparisons

For numbers, use these flags (not `<` or `>`):

```bash
a=10; b=20

[ "$a" -eq "$b" ]   # Equal
[ "$a" -ne "$b" ]   # Not equal
[ "$a" -lt "$b" ]   # Less than
[ "$a" -gt "$b" ]   # Greater than
[ "$a" -le "$b" ]   # Less than or equal
[ "$a" -ge "$b" ]   # Greater than or equal
```

| Operator | Meaning | Stands For |
|----------|---------|-----------|
| `-eq` | Equal | **eq**ual |
| `-ne` | Not equal | **n**ot **e**qual |
| `-lt` | Less than | **l**ess **t**han |
| `-gt` | Greater than | **g**reater **t**han |
| `-le` | Less or equal | **l**ess or **e**qual |
| `-ge` | Greater or equal | **g**reater or **e**qual |

### 5. File Test Operators

Test properties of files and directories:

```bash
if [ -f "/etc/passwd" ]; then echo "It's a regular file"; fi
if [ -d "/home" ]; then echo "It's a directory"; fi
```

| Operator | True if... |
|----------|-----------|
| `-e file` | File exists (any type) |
| `-f file` | Regular file exists |
| `-d file` | Directory exists |
| `-r file` | File is readable |
| `-w file` | File is writable |
| `-x file` | File is executable |
| `-s file` | File exists and is not empty (has **s**ize) |
| `-L file` | File is a symbolic link |
| `file1 -nt file2` | file1 is **n**ewer **t**han file2 |
| `file1 -ot file2` | file1 is **o**lder **t**han file2 |

### 6. Logical Operators

Combine multiple conditions:

```bash
# Inside [ ] — use -a (AND) and -o (OR)
[ "$age" -ge 18 -a "$has_id" = "yes" ]

# Inside [[ ]] — use && (AND) and || (OR)
[[ "$age" -ge 18 && "$has_id" = "yes" ]]

# NOT operator
[ ! -f "/tmp/lock" ]      # True if file does NOT exist
[[ ! -z "$name" ]]        # True if name is NOT empty
```

### 7. `for` Loops

> 💡 **Analogy:** A `for` loop is like an **assembly line** in a factory. Items come
> one by one on a conveyor belt, and the worker (your code) processes each item
> in the same way.

```bash
# Loop over a list of words
for city in Mumbai Delhi Bengaluru Chennai; do
    echo "City: $city"
done

# Loop over a range of numbers
for i in $(seq 1 5); do
    echo "Number: $i"
done

# C-style for loop
for ((i = 0; i < 5; i++)); do
    echo "i = $i"
done

# Loop over files
for file in /etc/*.conf; do
    echo "Config file: $file"
done
```

### 8. `while` and `until` Loops

```bash
# while — runs WHILE condition is true
count=1
while [ $count -le 5 ]; do
    echo "Count: $count"
    ((count++))
done

# until — runs UNTIL condition becomes true (opposite of while)
count=1
until [ $count -gt 5 ]; do
    echo "Count: $count"
    ((count++))
done
```

### 9. `case` Statement

Perfect for matching a variable against multiple patterns:

```bash
read -p "Enter a fruit: " fruit
case "$fruit" in
    apple|Apple)
        echo "🍎 You picked an apple!"
        ;;
    mango|Mango)
        echo "🥭 You picked a mango!"
        ;;
    banana|Banana)
        echo "🍌 You picked a banana!"
        ;;
    *)
        echo "Unknown fruit: $fruit"
        ;;
esac
```

### 10. `break` and `continue`

```bash
# break — exit the loop immediately
for i in $(seq 1 10); do
    if [ $i -eq 5 ]; then
        echo "Breaking at $i!"
        break
    fi
    echo "i = $i"
done

# continue — skip to the next iteration
for i in $(seq 1 10); do
    if [ $((i % 2)) -eq 0 ]; then
        continue    # Skip even numbers
    fi
    echo "Odd: $i"
done
```

### 11. Functions

Functions let you **reuse code**. Define once, call many times.

```bash
# Defining a function
greet() {
    local name="$1"    # local variable — only exists inside the function
    echo "Namaste, $name!"
}

# Calling the function
greet "Rahul"      # Namaste, Rahul!
greet "Priya"      # Namaste, Priya!

# Function with return value (exit code, 0-255 only)
is_even() {
    if [ $(($1 % 2)) -eq 0 ]; then
        return 0    # Success/true
    else
        return 1    # Failure/false
    fi
}

if is_even 4; then
    echo "4 is even"
fi

# To return strings, use echo and capture with $()
get_greeting() {
    echo "Hello, $1!"
}
message=$(get_greeting "Amit")
echo "$message"
```

### 12. Arrays

Bash supports **indexed arrays** (numbered) and **associative arrays** (key-value):

```bash
# Declaring an indexed array
fruits=("mango" "apple" "banana" "guava" "papaya")

# Accessing elements (0-indexed)
echo "${fruits[0]}"     # mango
echo "${fruits[2]}"     # banana

# Array length
echo "Total fruits: ${#fruits[@]}"    # 5

# All elements
echo "All: ${fruits[@]}"

# Iterating
for fruit in "${fruits[@]}"; do
    echo "  Fruit: $fruit"
done

# Adding elements
fruits+=("pineapple")

# Associative array (Bash 4+)
declare -A capitals
capitals[India]="New Delhi"
capitals[Japan]="Tokyo"
capitals[France]="Paris"

echo "Capital of India: ${capitals[India]}"
```

---

## 🧠 Key Terminology

| Term | Definition |
|------|-----------|
| **Conditional** | A statement that executes code based on whether a condition is true or false |
| **Test command** | Built-in command (`test` or `[ ]`) that evaluates an expression |
| **Loop** | A construct that repeats a block of code |
| **Iteration** | One pass through a loop |
| **Function** | A reusable block of code that can be called by name |
| **Local variable** | A variable that exists only within a function |
| **Array** | An ordered collection of values accessed by index |
| **Case statement** | A multi-way branch that matches patterns |
| **Exit code** | Return value of a function or command (0 = success) |

---

## 💡 Practice Tips

1. **Always quote your variables** in conditions: `[ "$var" = "value" ]` not `[ $var = "value" ]`.
2. **Use `[[ ]]`** over `[ ]` in Bash — fewer gotchas with empty variables and special chars.
3. **Test loops with small ranges first** — use `seq 1 3` before `seq 1 1000`.
4. **Use `local` in functions** — prevent variables from leaking into the global scope.
5. **Use `case` instead of long if/elif chains** — it's cleaner for string matching.
6. **Add `set -e`** at the top of scripts to exit on any error (good practice).
7. **Debug with `bash -x script.sh`** — trace mode shows every command being executed.
8. **Use `shellcheck`** — a free tool that finds bugs in your shell scripts.

---

## 📝 What's Next?

After completing this phase, you should be able to:
- ✅ Write scripts that make decisions with `if/elif/else`
- ✅ Compare strings, numbers, and test file properties
- ✅ Loop through lists, ranges, and files
- ✅ Use `case` for pattern matching
- ✅ Create and call reusable functions
- ✅ Work with arrays

Move on to **Phase 11: Disk, Storage & Archives** when you're comfortable with these concepts!
