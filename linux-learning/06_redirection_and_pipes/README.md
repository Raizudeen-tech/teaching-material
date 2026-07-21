# Phase 6: Input/Output Redirection & Pipes

Welcome to one of the most **powerful** features of Linux! 🎉 Redirection and pipes are what make the command line a true **superpower**. Once you master these concepts, you'll be able to chain simple commands together to accomplish incredibly complex tasks — all in a single line. This is where Linux really starts to feel magical!

---

## 🎯 What You'll Learn

- Understand the three standard streams: **stdin**, **stdout**, **stderr**
- Redirect output to files using `>` (overwrite) and `>>` (append)
- Redirect input from files using `<`
- Redirect error messages separately using `2>`
- Combine stdout and stderr with `2>&1`
- Discard unwanted output using `/dev/null`
- Chain commands together using **pipes** (`|`)
- Use `tee` to save and display output simultaneously
- Chain commands conditionally with `&&`, `||`, and `;`
- Pass output as arguments using `xargs`

---

## 📚 Key Concepts

### 1. The Three Standard Streams

Every Linux program has three default communication channels, called **file descriptors**:

> 💡 **Analogy:** Think of a program as a **chai stall**:
> - **stdin (fd 0)** = The **order window** — where customers give their orders (input comes in)
> - **stdout (fd 1)** = The **serving counter** — where finished chai goes out (normal output)
> - **stderr (fd 2)** = The **complaint box** — where error messages go (error output)

| Stream | File Descriptor | Default | Purpose |
|--------|----------------|---------|---------|
| **stdin** | 0 | Keyboard | Input to the program |
| **stdout** | 1 | Terminal screen | Normal output |
| **stderr** | 2 | Terminal screen | Error messages |

```bash
# Both stdout and stderr go to the screen by default
ls /home          # stdout → shows the listing
ls /nonexistent   # stderr → shows "No such file or directory"
```

### 2. Output Redirection — `>` and `>>`

> 💡 **Analogy:** Imagine stdout is water flowing from a tap. By default, it goes into the sink (your screen). With `>`, you **redirect** the water into a bottle (a file). With `>>`, you **add more water** to an already filled bottle without emptying it first.

```bash
# > overwrites the file (creates it if it doesn't exist)
echo "Hello, Rahul" > greeting.txt       # File contains: Hello, Rahul
echo "Hello, Priya" > greeting.txt       # File now contains: Hello, Priya (overwritten!)

# >> appends to the file (adds to the end)
echo "Line 1" > log.txt                  # File contains: Line 1
echo "Line 2" >> log.txt                 # File contains: Line 1\nLine 2
echo "Line 3" >> log.txt                 # File contains: Line 1\nLine 2\nLine 3
```

> ⚠️ **Warning:** Be very careful with `>` — it will **destroy** the existing contents of a file without asking! There is no undo. When in doubt, use `>>` to append.

### 3. Input Redirection — `<`

Instead of typing input from the keyboard, you can feed input from a file:

```bash
# Without redirection — wc reads from keyboard (you type, then Ctrl+D)
wc -l

# With input redirection — wc reads from a file
wc -l < /etc/passwd          # Counts lines in /etc/passwd

# sort reads from a file
sort < names.txt             # Sorts the contents of names.txt
```

### 4. Error Redirection — `2>` and `2>>`

Errors (stderr) go to the screen by default. You can redirect them separately:

```bash
# Redirect errors to a file
ls /nonexistent 2> errors.log          # Error goes to errors.log, nothing on screen

# Redirect errors and append
ls /also_fake 2>> errors.log           # Append error to errors.log

# Redirect stdout to one file, stderr to another
ls /home /nonexistent > output.txt 2> errors.txt
```

### 5. Combining stdout and stderr — `2>&1` and `&>`

Sometimes you want both normal output and errors to go to the same place:

```bash
# Method 1: 2>&1 (redirect stderr to wherever stdout is going)
ls /home /nonexistent > all_output.txt 2>&1

# Method 2: &> (shorthand — redirects both stdout and stderr)
ls /home /nonexistent &> all_output.txt

# Both produce the same result: all_output.txt contains both output AND errors
```

> 💡 **Reading `2>&1`:** "Send file descriptor 2 (stderr) to the same place as file descriptor 1 (stdout)."

### 6. The Black Hole — `/dev/null`

`/dev/null` is a special file that **discards** everything written to it. Think of it as a bottomless trash can.

```bash
# Suppress error messages (you don't care about errors)
find / -name "config.txt" 2>/dev/null         # Search without error spam

# Suppress all output (run silently)
command &>/dev/null                             # No output at all

# Suppress only normal output, keep errors
command > /dev/null                             # Errors still show on screen
```

### 7. Pipes — The Assembly Line (`|`)

> 💡 **Analogy:** Think of pipes like an **assembly line in a factory**:
> - Station 1 (`cat`) picks up raw materials (reads a file)
> - Station 2 (`grep`) filters out defective items (finds matching lines)
> - Station 3 (`sort`) arranges items in order (sorts results)
> - Station 4 (`head`) takes only the first few items off the line
>
> Each station does ONE simple job, but the assembly line creates a powerful workflow!

```bash
# The pipe | sends the OUTPUT of one command as INPUT to the next
cat /etc/passwd | grep "bash"              # Find users with bash shell
cat /etc/passwd | grep "bash" | wc -l      # Count them
ls -la | sort -k5 -n                       # List files sorted by size
history | grep "apt" | tail -5             # Last 5 apt commands you ran
```

```bash
# Real-world examples
ps aux | grep firefox                      # Find Firefox processes
df -h | grep "/$"                          # Check root partition space
cat access.log | cut -d' ' -f1 | sort | uniq -c | sort -rn | head -10
#  └── Read log    └── Get IPs    └── Sort  └── Count   └── Top 10
```

### 8. `tee` — Save AND Display

`tee` is like a **T-junction in a pipe** — it sends output to both the screen AND a file simultaneously.

```bash
# Without tee: output goes only to file, nothing on screen
ls -la > listing.txt

# With tee: output goes to screen AND file
ls -la | tee listing.txt

# Append mode with tee
echo "new entry" | tee -a log.txt

# Save intermediate results in a pipeline
cat /etc/passwd | tee all_users.txt | grep "bash" | tee bash_users.txt | wc -l
```

### 9. Command Chaining — `&&`, `||`, `;`

Chain multiple commands together based on success or failure:

| Operator | Meaning | Example |
|----------|---------|---------|
| `;` | Run next command **regardless** | `mkdir dir; cd dir` |
| `&&` | Run next command **only if previous succeeds** | `make && make install` |
| `\|\|` | Run next command **only if previous fails** | `ping -c1 google.com \|\| echo "No internet"` |

```bash
# ; — run both no matter what
echo "Step 1"; echo "Step 2"

# && — run second only if first succeeds
mkdir /tmp/myproject && cd /tmp/myproject && echo "Ready!"

# || — run second only if first fails (fallback/error handling)
ping -c1 8.8.8.8 &>/dev/null || echo "⚠️  No internet connection!"

# Combining && and || for if-then-else style
test -f config.txt && echo "Config exists ✅" || echo "Config missing ❌"
```

### 10. `xargs` — Building Commands from Input

`xargs` takes input from a pipe and uses it as **arguments** for another command:

```bash
# Find files and delete them (xargs passes filenames to rm)
find /tmp -name "*.log" -mtime +7 | xargs rm -f

# Same thing, handling filenames with spaces
find /tmp -name "*.log" -print0 | xargs -0 rm -f

# Download multiple URLs from a file
cat urls.txt | xargs -n1 wget

# Create directories from a list
echo "dir1 dir2 dir3" | xargs mkdir -p

# Run a command for each line of input (-I replaces {} with each line)
cat servers.txt | xargs -I {} ping -c1 {}
```

---

## 🧠 Key Terminology

| Term | Definition |
|------|-----------|
| **stdin** | Standard input (fd 0) — where a program reads input from |
| **stdout** | Standard output (fd 1) — where normal output goes |
| **stderr** | Standard error (fd 2) — where error messages go |
| **File descriptor** | A number that identifies an open I/O channel (0, 1, 2, ...) |
| **Redirect (`>`)** | Send output to a file instead of the screen |
| **Append (`>>`)** | Add output to the end of a file |
| **Pipe (`\|`)** | Send one command's output as another command's input |
| **/dev/null** | A special "black hole" file that discards all input |
| **tee** | Split output to both screen and file simultaneously |
| **xargs** | Convert piped input into command-line arguments |

---

## 💡 Practice Tips

1. **Start with simple pipes** — `ls | grep pattern` is a great first pipe to practice.
2. **Build pipes incrementally** — add one command at a time and check the output at each step.
3. **Use `>` carefully** — always double-check before redirecting with `>`. Use `>>` when unsure.
4. **Remember: `2>&1` order matters** — `command > file 2>&1` works, but `command 2>&1 > file` does NOT redirect stderr to the file!
5. **Use `tee` for debugging** — insert `tee /tmp/debug.txt` in the middle of a pipeline to see intermediate results.
6. **`/dev/null` is your friend** — use it to suppress noisy error messages from commands like `find`.
7. **Think in streams** — every command is a little machine with an input and output. Pipes connect these machines.

---

## 📝 What's Next?

After completing this phase, you should be able to:
- ✅ Redirect stdout, stderr, or both to files
- ✅ Chain 3+ commands together using pipes
- ✅ Use `tee` to save pipeline output at any stage
- ✅ Suppress unwanted output with `/dev/null`
- ✅ Chain commands conditionally with `&&` and `||`
- ✅ Use `xargs` to feed piped input as command arguments

Move on to **Phase 7: Finding & Searching** when you're comfortable with these concepts!
