#!/bin/bash
# =============================================================================
# Phase 9: Shell Scripting Basics — Solutions
# =============================================================================
# Full solutions to all exercises. Try to solve them yourself before looking!
# =============================================================================


# =============================================================================
# SOLUTION 1: Personal Info Script
# =============================================================================
echo "========================================"
echo "Solution 1: Personal Info Script"
echo "========================================"

name="Rahul"
age=25
city="Bengaluru"
food="biryani"

echo "Hi! I'm $name, $age years old, from ${city}. I love ${food}!"

# Alternative: using printf
printf "Hi! I'm %s, %d years old, from %s. I love %s!\n" "$name" "$age" "$city" "$food"

echo ""


# =============================================================================
# SOLUTION 2: Swap Two Variables
# =============================================================================
echo "========================================"
echo "Solution 2: Swap Two Variables"
echo "========================================"

a=10
b=20
echo "Before: a=$a, b=$b"

# Method 1: Using arithmetic (no temp variable)
a=$((a + b))    # a = 30
b=$((a - b))    # b = 10 (original a)
a=$((a - b))    # a = 20 (original b)

echo "After:  a=$a, b=$b"

echo ""

# Method 2 (alternative): Using a temp variable
echo "Alternative with temp variable:"
a=10; b=20
echo "Before: a=$a, b=$b"
temp=$a
a=$b
b=$temp
echo "After:  a=$a, b=$b"

# Method 3 (alternative): Bash-specific trick
echo "Alternative with Bash trick:"
a=10; b=20
echo "Before: a=$a, b=$b"
read a b <<< "$b $a"
echo "After:  a=$a, b=$b"

echo ""


# =============================================================================
# SOLUTION 3: Command Substitution Practice
# =============================================================================
echo "========================================"
echo "Solution 3: Command Substitution Practice"
echo "========================================"

current_date=$(date +%d-%m-%Y)
file_count=$(ls /etc 2>/dev/null | wc -l)
default_shell=$SHELL
free_memory=$(free -h 2>/dev/null | grep Mem | awk '{print $4}' || echo "N/A")

printf "%-15s : %s\n" "Date" "$current_date"
printf "%-15s : %s\n" "Files in /etc" "$file_count"
printf "%-15s : %s\n" "Default Shell" "$default_shell"
printf "%-15s : %s\n" "Free Memory" "$free_memory"

echo ""


# =============================================================================
# SOLUTION 4: Simple Calculator
# =============================================================================
echo "========================================"
echo "Solution 4: Simple Calculator"
echo "========================================"

num1=45
num2=7

echo "$num1 + $num2  = $((num1 + num2))"
echo "$num1 - $num2  = $((num1 - num2))"
echo "$num1 * $num2  = $((num1 * num2))"
echo "$num1 / $num2  = $((num1 / num2))"
echo "$num1 % $num2  = $((num1 % num2))"

# Bonus: decimal division with bc
if command -v bc &>/dev/null; then
    decimal_result=$(echo "scale=2; $num1 / $num2" | bc)
    echo "$num1 / $num2  = $decimal_result (decimal with bc)"
fi

echo ""


# =============================================================================
# SOLUTION 5: String Length & Manipulation
# =============================================================================
echo "========================================"
echo "Solution 5: String Length & Manipulation"
echo "========================================"

sentence="Learning Linux is fun and powerful"

echo "Full sentence: $sentence"
echo "Length: ${#sentence}"
echo "First 14 chars: ${sentence:0:14}"
echo "From pos 15: ${sentence:15}"
echo "Replaced: ${sentence/Linux/Bash}"
echo "Uppercase: ${sentence^^}"

# Alternative: lowercase
echo "Lowercase: ${sentence,,}"
# First char uppercase
echo "Capitalize: ${sentence^}"

echo ""


# =============================================================================
# SOLUTION 6: Formatted Report with printf
# =============================================================================
echo "========================================"
echo "Solution 6: Formatted Report with printf"
echo "========================================"

student="Priya Sharma"
roll=42

echo "Student: $student"
echo "Roll No: $roll"
echo ""

printf "%-12s %5s %5s\n" "Subject" "Marks" "Grade"
printf "%-12s %5s %5s\n" "--------" "-----" "-----"
printf "%-12s %5d %5s\n" "Math" 92 "A"
printf "%-12s %5d %5s\n" "Science" 78 "B"
printf "%-12s %5d %5s\n" "English" 85 "A"
printf "%-12s %5d %5s\n" "Hindi" 88 "A"
printf "%-12s %5d %5s\n" "Computer" 95 "A"
printf "%-12s %5s %5s\n" "--------" "-----" "-----"

total=$((92 + 78 + 85 + 88 + 95))
max=$((5 * 100))
percentage=$(echo "scale=1; $total * 100 / $max" | bc 2>/dev/null || echo "$((total * 100 / max))")

printf "%-12s %5d\n" "Total" "$total"
printf "%-12s %4s%%\n" "Percentage" "$percentage"

echo ""


# =============================================================================
# SOLUTION 7: Exit Code Checker
# =============================================================================
echo "========================================"
echo "Solution 7: Exit Code Checker"
echo "========================================"

check_command() {
    local description="$1"
    shift
    "$@" > /dev/null 2>&1
    local exit_code=$?
    if [ $exit_code -eq 0 ]; then
        echo "  Command: $description"
        echo "  Result: ✅ SUCCESS (exit code: $exit_code)"
    else
        echo "  Command: $description"
        echo "  Result: ❌ FAILED (exit code: $exit_code)"
    fi
    echo ""
}

check_command "ls /etc/passwd" ls /etc/passwd
check_command "ls /nonexistent/path" ls /nonexistent/path
check_command "grep 'root' /etc/passwd" grep "root" /etc/passwd
check_command "grep 'zzz_fake_user_zzz' /etc/passwd" grep "zzz_fake_user_zzz" /etc/passwd

# Create and check temp directory
tmp_dir="/tmp/exercise7_test_$$"
check_command "mkdir $tmp_dir" mkdir -p "$tmp_dir"
rmdir "$tmp_dir" 2>/dev/null

echo ""


# =============================================================================
# SOLUTION 8: Positional Parameters Script
# =============================================================================
echo "========================================"
echo "Solution 8: Positional Parameters Script"
echo "========================================"

greet_user() {
    if [ $# -eq 0 ]; then
        echo "Usage: greet_user <name> <city>"
    elif [ $# -eq 1 ]; then
        echo "Missing city! Usage: greet_user <name> <city>"
    else
        echo "Namaste, $1! Welcome from $2!"
    fi
}

greet_user "Rahul" "Mumbai"
greet_user "Deepa"
greet_user

# Alternative: using a case statement on $#
echo ""
echo "Alternative approach:"

greet_user_v2() {
    case $# in
        0) echo "Usage: greet_user <name> <city>" ;;
        1) echo "Missing city! Usage: greet_user <name> <city>" ;;
        *) echo "Namaste, $1! Welcome from $2!" ;;
    esac
}

greet_user_v2 "Amit" "Chennai"
greet_user_v2 "Priya"
greet_user_v2

echo ""


# =============================================================================
# SOLUTION 9: System Info Reporter
# =============================================================================
echo "========================================"
echo "Solution 9: System Info Reporter"
echo "========================================"

# Gather info using command substitution
sys_hostname=$(hostname 2>/dev/null || echo "unknown")
sys_user=$(whoami)
sys_kernel=$(uname -r)
sys_uptime=$(uptime -p 2>/dev/null || uptime | awk -F'up' '{print $2}' | awk -F',' '{print $1}')
sys_date=$(date "+%Y-%m-%d %H:%M:%S")
sys_disk=$(df -h / | tail -1 | awk '{print $5}')
sys_procs=$(ps aux | wc -l)

echo "╔══════════════════════════════════════════╗"
echo "║         SYSTEM STATUS REPORT              ║"
echo "╠══════════════════════════════════════════╣"
printf "║ %-12s : %-26s ║\n" "Hostname" "$sys_hostname"
printf "║ %-12s : %-26s ║\n" "User" "$sys_user"
printf "║ %-12s : %-26s ║\n" "Kernel" "$sys_kernel"
printf "║ %-12s : %-26s ║\n" "Date/Time" "$sys_date"
printf "║ %-12s : %-26s ║\n" "Disk Usage" "$sys_disk"
printf "║ %-12s : %-26s ║\n" "Processes" "$sys_procs"
echo "╚══════════════════════════════════════════╝"

echo ""
echo "Top 3 memory-consuming processes:"
printf "  %-10s %-6s %s\n" "USER" "%MEM" "COMMAND"
printf "  %-10s %-6s %s\n" "----" "----" "-------"
ps aux --sort=-%mem 2>/dev/null | head -4 | tail -3 | while read -r user pid cpu mem vsz rss tty stat start time cmd; do
    printf "  %-10s %-6s %s\n" "$user" "$mem" "$cmd"
done

echo ""


# =============================================================================
# SOLUTION 10: Quote Challenge
# =============================================================================
echo "========================================"
echo "Solution 10: Quote Challenge"
echo "========================================"

name="Linux"
price=500

# Task 1: Print exactly: Hello, $name (literal $)
echo 'Hello, $name'
# Alternative: echo "Hello, \$name"

# Task 2: Print exactly: Hello, Linux (expand variable)
echo "Hello, $name"

# Task 3: Print exactly: It costs ₹500 for "Linux" course
echo "It costs ₹${price} for \"${name}\" course"
# Alternative: echo 'It costs ₹'"$price"' for "'"$name"'" course'

# Task 4: Print with actual date and user (command substitution)
echo "The date is $(date +%Y-%m-%d) and user is $(whoami)"

# Task 5: Print exactly: She said 'I love Linux!'
echo "She said 'I love ${name}!'"
# Alternative: echo 'She said '"'"'I love Linux!'"'"

# Task 6: Print exactly: Path is $HOME/projects (literal $HOME)
echo 'Path is $HOME/projects'
# Alternative: echo "Path is \$HOME/projects"

# Task 7: Print expanded $HOME followed by /projects
echo "${HOME}/projects"
# Alternative: echo "$HOME/projects"

echo ""

echo "========================================"
echo "All solutions complete! Great work! 🎉"
echo "========================================"
