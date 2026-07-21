#!/bin/bash
# =============================================================================
# Phase 9: Shell Scripting Basics — Code Examples
# =============================================================================
# This file demonstrates all shell scripting basics with clear,
# well-commented examples. Run this file with: bash examples.sh
# =============================================================================


# =============================================================================
# EXAMPLE 1: Your First Shell Script
# =============================================================================
echo "========================================"
echo "Example 1: Your First Shell Script"
echo "========================================"

# The shebang (#!/bin/bash) at the top tells the system to use Bash.
# Every script should start with it!

echo "Hello! This is your first shell script."
echo "Script name: $0"
echo "Current date: $(date)"
echo "Current user: $(whoami)"
echo "Current directory: $(pwd)"

echo ""


# =============================================================================
# EXAMPLE 2: Variables — Declaring and Using
# =============================================================================
echo "========================================"
echo "Example 2: Variables"
echo "========================================"

# Declaring variables — NO spaces around the = sign!
name="Rahul"
age=25
city="Bengaluru"
balance=15000

echo "Name: $name"
echo "Age: $age"
echo "City: $city"
echo "Bank Balance: ₹$balance"

# Using ${} for clarity — essential when variable is next to other text
echo ""
echo "Using \${} braces:"
file_prefix="report"
echo "File: ${file_prefix}_2024.txt"       # report_2024.txt
echo "File: ${file_prefix}_final.pdf"      # report_final.pdf
# Without braces, $file_prefix_2024 would look for variable "file_prefix_2024"

# Variable length
greeting="Namaste"
echo "The word '$greeting' has ${#greeting} characters."

# Default values
echo "HOME directory: ${HOME}"
echo "Unset variable with default: ${UNDEFINED_VAR:-'not set'}"

echo ""


# =============================================================================
# EXAMPLE 3: Quoting Rules — The Tricky Part!
# =============================================================================
echo "========================================"
echo "Example 3: Quoting Rules"
echo "========================================"

name="Priya"

# Double quotes: variables ARE expanded
echo "Double quotes: Hello, $name!"           # Hello, Priya!

# Single quotes: everything is LITERAL (no expansion)
echo 'Single quotes: Hello, $name!'           # Hello, $name!

# No quotes: works for simple words, but risky with spaces
echo No quotes: Hello, $name!                 # Hello, Priya!

# Why quoting matters with spaces:
greeting="Hello World"
# Without quotes, the shell splits "Hello" and "World" into two arguments
echo "With quotes: '$greeting'"
# This is why you should ALWAYS quote your variables: "$var"

# Escaping special characters
echo "Price: ₹500 for the \"special\" item"
echo "Backslash: \\"
echo 'Single quotes can'\''t contain single quotes easily'

# Mixing quotes
echo "She said: 'Namaste, $name!'"            # Variables expand inside ""
echo 'She said: "Namaste, '"$name"'!"'        # Concatenating different quotes

echo ""


# =============================================================================
# EXAMPLE 4: Reading User Input
# =============================================================================
echo "========================================"
echo "Example 4: Reading User Input (Simulated)"
echo "========================================"

# NOTE: In a real interactive script, these would pause for user input.
# Here we simulate with pre-set values for demonstration.

# Basic read with prompt
# read -p "Enter your name: " user_name    # (uncomment for interactive use)
user_name="Amit"
echo "Simulated input: name = $user_name"
echo "Hello, $user_name! Welcome to Linux scripting."

# Reading multiple values
# read -p "Enter first and last name: " first last
first="Deepa"
last="Sharma"
echo "Simulated input: first=$first, last=$last"
echo "Full name: $first $last"

# Read with a default timeout
echo ""
echo "In real scripts, you can use:"
echo "  read -p 'Enter name: ' name           # Basic prompt"
echo "  read -sp 'Password: ' pass            # Silent (hidden) input"
echo "  read -t 5 -p 'Quick! ' answer         # 5-second timeout"
echo "  read -n 1 -p 'Press any key...' key   # Read single character"

echo ""


# =============================================================================
# EXAMPLE 5: echo vs printf
# =============================================================================
echo "========================================"
echo "Example 5: echo vs printf"
echo "========================================"

# echo — simple and quick
echo "Hello from echo!"
echo -n "No newline: "    # -n suppresses newline
echo "this continues on the same line"
echo -e "Escape sequences: \tTab \tTab"        # -e enables escapes
echo -e "Line1\nLine2\nLine3"                  # \n for newline

echo ""

# printf — powerful formatting, no auto-newline
printf "Hello from printf!\n"
printf "Name: %-15s Age: %d\n" "Rahul" 25
printf "Name: %-15s Age: %d\n" "Priya" 22
printf "Name: %-15s Age: %d\n" "Amit" 30

echo ""

# printf for formatted tables
printf "\n%-20s %10s %10s\n" "Item" "Qty" "Price(₹)"
printf "%-20s %10d %10.2f\n" "Notebooks" 5 250.00
printf "%-20s %10d %10.2f\n" "Pens" 10 150.00
printf "%-20s %10d %10.2f\n" "Erasers" 3 30.00

echo ""


# =============================================================================
# EXAMPLE 6: Command Substitution
# =============================================================================
echo "========================================"
echo "Example 6: Command Substitution"
echo "========================================"

# Modern syntax: $(command) — RECOMMENDED
current_date=$(date +%Y-%m-%d)
current_time=$(date +%H:%M:%S)
logged_users=$(who | wc -l)
disk_usage=$(df -h / | tail -1 | awk '{print $5}')
kernel=$(uname -r)

echo "Date: $current_date"
echo "Time: $current_time"
echo "Logged-in users: $logged_users"
echo "Root disk usage: $disk_usage"
echo "Kernel version: $kernel"

echo ""

# Old syntax: backticks — avoid this
old_style_date=`date +%Y-%m-%d`
echo "Old style (backticks): $old_style_date"

# Nesting — $() makes this easy, backticks make it painful
echo "Files in home: $(ls $(echo $HOME) | wc -l)"
# With backticks, nesting requires escaping: `ls \`echo $HOME\` | wc -l`

echo ""


# =============================================================================
# EXAMPLE 7: Arithmetic Operations
# =============================================================================
echo "========================================"
echo "Example 7: Arithmetic"
echo "========================================"

a=25
b=7

# Method 1: $(( )) — BEST method
echo "--- Using \$(( )) ---"
echo "$a + $b = $((a + b))"
echo "$a - $b = $((a - b))"
echo "$a * $b = $((a * b))"
echo "$a / $b = $((a / b))"       # Integer division: 3
echo "$a % $b = $((a % b))"       # Remainder: 4
echo "2 ^ 10 = $((2 ** 10))"      # Power: 1024

echo ""

# Increment and decrement
counter=0
echo "Counter: $counter"
((counter++))
echo "After counter++: $counter"
((counter += 5))
echo "After counter += 5: $counter"
((counter--))
echo "After counter--: $counter"

echo ""

# Method 2: let
echo "--- Using let ---"
let "x = 100 + 50"
echo "let: x = $x"
let "x /= 3"
echo "let: x /= 3 → $x"

echo ""

# Method 3: expr (old-style, avoid in new scripts)
echo "--- Using expr ---"
result=$(expr 15 + 8)
echo "expr: 15 + 8 = $result"
# Note: * must be escaped with expr
result=$(expr 6 \* 7)
echo "expr: 6 * 7 = $result"

echo ""

# For decimal math, use bc
echo "--- Using bc for decimals ---"
echo "10 / 3 = $(echo 'scale=2; 10 / 3' | bc)"
echo "sqrt(144) = $(echo 'sqrt(144)' | bc)"
pi=$(echo "scale=10; 4*a(1)" | bc -l)
echo "Pi ≈ $pi"

echo ""


# =============================================================================
# EXAMPLE 8: Exit Codes
# =============================================================================
echo "========================================"
echo "Example 8: Exit Codes"
echo "========================================"

# Successful command
echo "Running: ls /tmp > /dev/null"
ls /tmp > /dev/null 2>&1
echo "Exit code: $? (0 = success)"

echo ""

# Failed command
echo "Running: ls /this_does_not_exist"
ls /this_does_not_exist 2>/dev/null
echo "Exit code: $? (non-zero = failure)"

echo ""

# Using exit codes in logic
echo "Checking if /etc/passwd exists..."
if ls /etc/passwd > /dev/null 2>&1; then
    echo "  ✅ File exists! (exit code was 0)"
else
    echo "  ❌ File not found! (exit code was non-zero)"
fi

echo ""

# grep exit codes
echo "Searching for 'root' in /etc/passwd..."
grep -q "root" /etc/passwd
echo "  Exit code: $? (0 means pattern was found)"

echo "Searching for 'xyznonexistent' in /etc/passwd..."
grep -q "xyznonexistent" /etc/passwd
echo "  Exit code: $? (1 means pattern was NOT found)"

echo ""


# =============================================================================
# EXAMPLE 9: Positional Parameters
# =============================================================================
echo "========================================"
echo "Example 9: Positional Parameters"
echo "========================================"

# When this script is run as: bash examples.sh arg1 arg2 arg3
# $0 = examples.sh, $1 = arg1, $2 = arg2, $3 = arg3

echo "Script name (\$0): $0"
echo "Number of arguments (\$#): $#"
echo "All arguments (\$@): $@"
echo "Process ID (\$\$): $$"

echo ""

# Demonstrating with a function (since we can't change script args here)
demo_params() {
    echo "  Inside function:"
    echo "  \$0 (always script name): $0"
    echo "  \$1: $1"
    echo "  \$2: $2"
    echo "  \$3: $3"
    echo "  \$#: $#"
    echo "  \$@: $@"
}

echo "Calling function with: Mumbai Delhi Kolkata"
demo_params "Mumbai" "Delhi" "Kolkata"

echo ""

# Difference between $@ and $*
echo "--- \$@ vs \$* ---"
show_difference() {
    echo "Using \"\$@\" (each arg is separate):"
    for arg in "$@"; do
        echo "  Arg: '$arg'"
    done
    echo ""
    echo "Using \"\$*\" (all args as one string):"
    for arg in "$*"; do
        echo "  Arg: '$arg'"
    done
}

show_difference "Hello World" "Namaste" "Good Morning"

echo ""


# =============================================================================
# EXAMPLE 10: Putting It All Together — A Greeting Script
# =============================================================================
echo "========================================"
echo "Example 10: Complete Script — System Info"
echo "========================================"

# A practical script that gathers and displays system information

echo "╔══════════════════════════════════════╗"
echo "║       SYSTEM INFORMATION REPORT      ║"
echo "╚══════════════════════════════════════╝"

printf "%-20s : %s\n" "Hostname" "$(hostname)"
printf "%-20s : %s\n" "Username" "$(whoami)"
printf "%-20s : %s\n" "Date" "$(date +%Y-%m-%d)"
printf "%-20s : %s\n" "Time" "$(date +%H:%M:%S)"
printf "%-20s : %s\n" "Kernel" "$(uname -r)"
printf "%-20s : %s\n" "Uptime" "$(uptime -p 2>/dev/null || echo 'N/A')"
printf "%-20s : %s\n" "Shell" "$SHELL"
printf "%-20s : %s\n" "Home Directory" "$HOME"
printf "%-20s : %s\n" "Disk Usage (/)" "$(df -h / | tail -1 | awk '{print $5}')"

echo ""


# =============================================================================
# EXAMPLE 11: Special Variables Summary
# =============================================================================
echo "========================================"
echo "Example 11: Special Variables Reference"
echo "========================================"

echo "Common special variables:"
printf "  %-10s : %s\n" "\$?" "Exit code of last command"
printf "  %-10s : %s\n" "\$\$" "PID of current script ($$)"
printf "  %-10s : %s\n" "\$!" "PID of last background process"
printf "  %-10s : %s\n" "\$0" "Script name ($0)"
printf "  %-10s : %s\n" "\$#" "Number of arguments ($#)"
printf "  %-10s : %s\n" "\$@" "All arguments (separate words)"
printf "  %-10s : %s\n" "\$*" "All arguments (single string)"
printf "  %-10s : %s\n" "\$HOME" "$HOME"
printf "  %-10s : %s\n" "\$USER" "$USER"
printf "  %-10s : %s\n" "\$PATH" "(too long to show)"

echo ""


# =============================================================================
# EXAMPLE 12: Practical — Simple Calculator
# =============================================================================
echo "========================================"
echo "Example 12: Simple Calculator"
echo "========================================"

# A calculator using arithmetic expansion
calc() {
    local num1=$1
    local op=$2
    local num2=$3

    case "$op" in
        "+") echo "$num1 + $num2 = $((num1 + num2))" ;;
        "-") echo "$num1 - $num2 = $((num1 - num2))" ;;
        "x") echo "$num1 × $num2 = $((num1 * num2))" ;;
        "/")
            if [ "$num2" -eq 0 ]; then
                echo "Error: Division by zero!"
            else
                echo "$num1 ÷ $num2 = $((num1 / num2)) (remainder: $((num1 % num2)))"
            fi
            ;;
        *) echo "Unknown operator: $op" ;;
    esac
}

echo "Calculator demo:"
calc 15 "+" 8
calc 100 "-" 37
calc 12 "x" 9
calc 50 "/" 7
calc 10 "/" 0

echo ""

echo "========================================"
echo "End of Examples! Now try the exercises."
echo "========================================"
