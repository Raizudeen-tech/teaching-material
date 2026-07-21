#!/bin/bash
# =============================================================================
# Phase 9: Shell Scripting Basics — Exercises
# =============================================================================
# Complete each exercise by writing your code where it says "YOUR CODE HERE".
# Test your solutions by running: bash exercises.sh
#
# Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Challenging
# =============================================================================


# =============================================================================
# EXERCISE 1: Personal Info Script ⭐
# =============================================================================
# Create variables for your name, age, city, and favorite food.
# Print them in a formatted message like:
#   "Hi! I'm Rahul, 25 years old, from Bengaluru. I love biryani!"
#
# Requirements:
# - Use at least 4 variables
# - Use both $VAR and ${VAR} syntax at least once each
# - Use double quotes for the echo statement
#
# Hint: name="Rahul"; echo "I'm $name"
# -----------------------------------------------------------------------------

echo "========================================"
echo "Exercise 1: Personal Info Script"
echo "========================================"

# YOUR CODE HERE


echo ""


# =============================================================================
# EXERCISE 2: Swap Two Variables ⭐
# =============================================================================
# Given two variables a=10 and b=20, swap their values WITHOUT using
# a third variable. Print before and after.
#
# Expected output:
#   Before: a=10, b=20
#   After:  a=20, b=10
#
# Hint: You can use arithmetic! a=$((a + b)); b=$((a - b)); ...
# Or use a clever Bash trick with a temp variable (allowed for beginners).
# -----------------------------------------------------------------------------

echo "========================================"
echo "Exercise 2: Swap Two Variables"
echo "========================================"

a=10
b=20
echo "Before: a=$a, b=$b"

# YOUR CODE HERE

echo "After:  a=$a, b=$b"

echo ""


# =============================================================================
# EXERCISE 3: Command Substitution Practice ⭐
# =============================================================================
# Using command substitution $(), store the following in variables and print them:
# 1. Current date in DD-MM-YYYY format
# 2. Number of files in /etc directory
# 3. Your default shell
# 4. Amount of free memory (use: free -h | grep Mem | awk '{print $4}')
#
# Expected output (values will vary):
#   Date:        18-07-2024
#   Files in /etc: 234
#   Default Shell: /bin/bash
#   Free Memory: 2.3Gi
#
# Hint: date +%d-%m-%Y, ls /etc | wc -l, echo $SHELL
# -----------------------------------------------------------------------------

echo "========================================"
echo "Exercise 3: Command Substitution Practice"
echo "========================================"

# YOUR CODE HERE


echo ""


# =============================================================================
# EXERCISE 4: Simple Calculator ⭐⭐
# =============================================================================
# Write a calculator that takes two numbers and an operator as variables
# and performs the calculation using $(( )).
#
# Set these variables:
#   num1=45
#   num2=7
#
# Print the results of: addition, subtraction, multiplication,
# integer division, and remainder (modulo).
#
# Expected output:
#   45 + 7  = 52
#   45 - 7  = 38
#   45 * 7  = 315
#   45 / 7  = 6
#   45 % 7  = 3
#
# Bonus: Also calculate using bc for decimal division
# Hint: echo "scale=2; $num1 / $num2" | bc
# -----------------------------------------------------------------------------

echo "========================================"
echo "Exercise 4: Simple Calculator"
echo "========================================"

num1=45
num2=7

# YOUR CODE HERE


echo ""


# =============================================================================
# EXERCISE 5: String Length & Manipulation ⭐⭐
# =============================================================================
# Given the variable: sentence="Learning Linux is fun and powerful"
#
# Using variable operations, print:
# 1. The length of the sentence
# 2. The first 14 characters (hint: ${var:0:14})
# 3. Characters from position 15 onwards (hint: ${var:15})
# 4. The sentence with "Linux" replaced by "Bash" (hint: ${var/old/new})
# 5. The sentence in UPPERCASE (hint: ${var^^})
#
# Expected output:
#   Full sentence: Learning Linux is fun and powerful
#   Length: 35
#   First 14 chars: Learning Linux
#   From pos 15: is fun and powerful
#   Replaced: Learning Bash is fun and powerful
#   Uppercase: LEARNING LINUX IS FUN AND POWERFUL
# -----------------------------------------------------------------------------

echo "========================================"
echo "Exercise 5: String Length & Manipulation"
echo "========================================"

sentence="Learning Linux is fun and powerful"

# YOUR CODE HERE


echo ""


# =============================================================================
# EXERCISE 6: Formatted Report with printf ⭐⭐
# =============================================================================
# Using printf, create a formatted table showing a student report card.
# Use the following data:
#
#   Student: Priya Sharma
#   Roll No: 42
#
#   Subject     Marks    Grade
#   ---------   -----    -----
#   Math          92      A
#   Science       78      B
#   English       85      A
#   Hindi         88      A
#   Computer      95      A
#
# Requirements:
# - Use printf for aligned columns (%-12s, %5d, %5s format)
# - Add a header separator line
# - Calculate and show total and percentage at the bottom
#
# Hint: printf "%-12s %5d %5s\n" "Math" 92 "A"
# -----------------------------------------------------------------------------

echo "========================================"
echo "Exercise 6: Formatted Report with printf"
echo "========================================"

# YOUR CODE HERE


echo ""


# =============================================================================
# EXERCISE 7: Exit Code Checker ⭐⭐
# =============================================================================
# Write a series of commands and check their exit codes.
# For each command, print whether it succeeded or failed.
#
# Commands to check:
# 1. Check if /etc/passwd exists (ls /etc/passwd)
# 2. Check if /nonexistent/path exists
# 3. Check if "root" appears in /etc/passwd (grep -q "root" /etc/passwd)
# 4. Check if "zzz_fake_user_zzz" appears in /etc/passwd
# 5. Try to create a directory in /tmp and check success
#
# Expected output format:
#   Command: ls /etc/passwd
#   Result: ✅ SUCCESS (exit code: 0)
#
# Hint: Run the command, then check $?. if [ $? -eq 0 ]; then ...
# -----------------------------------------------------------------------------

echo "========================================"
echo "Exercise 7: Exit Code Checker"
echo "========================================"

# YOUR CODE HERE


echo ""


# =============================================================================
# EXERCISE 8: Positional Parameters Script ⭐⭐
# =============================================================================
# Write a function called "greet_user" that:
# - Takes 2 arguments: name and city
# - Prints: "Namaste, <name>! Welcome from <city>!"
# - If no arguments are given, prints: "Usage: greet_user <name> <city>"
# - If only 1 argument is given, prints: "Missing city! Usage: greet_user <name> <city>"
#
# Test it with:
#   greet_user "Rahul" "Mumbai"
#   greet_user "Deepa"
#   greet_user
#
# Expected output:
#   Namaste, Rahul! Welcome from Mumbai!
#   Missing city! Usage: greet_user <name> <city>
#   Usage: greet_user <name> <city>
#
# Hint: Check $# for number of arguments
# -----------------------------------------------------------------------------

echo "========================================"
echo "Exercise 8: Positional Parameters Script"
echo "========================================"

# YOUR CODE HERE (define the function, then call it 3 times)


echo ""


# =============================================================================
# EXERCISE 9: System Info Reporter ⭐⭐⭐
# =============================================================================
# Write a mini system info script that:
# 1. Gets and displays: hostname, username, kernel version, uptime, date/time
# 2. Shows disk usage of / partition (percentage used)
# 3. Shows how many processes are running (ps aux | wc -l)
# 4. Shows the top 3 memory-consuming processes (ps aux --sort=-%mem | head -4)
# 5. Wraps everything in a nice formatted box using printf
#
# Use command substitution for all values.
# Use printf for aligned output.
#
# Expected output (values will vary):
#   ╔══════════════════════════════════════╗
#   ║       SYSTEM STATUS REPORT           ║
#   ╠══════════════════════════════════════╣
#   ║ Hostname  : mycomputer               ║
#   ║ User      : rahul                    ║
#   ║ Kernel    : 5.15.0-generic           ║
#   ...
#
# Hint: hostname, whoami, uname -r, uptime -p, date, df -h /, ps aux
# -----------------------------------------------------------------------------

echo "========================================"
echo "Exercise 9: System Info Reporter"
echo "========================================"

# YOUR CODE HERE


echo ""


# =============================================================================
# EXERCISE 10: Quote Challenge ⭐⭐⭐
# =============================================================================
# This exercise tests your understanding of quoting rules.
# For each task, use the CORRECT type of quoting to produce the expected output.
#
# Given: name="Linux" and price=500
#
# Task 1: Print exactly: Hello, $name    (dollar sign should be literal)
# Task 2: Print exactly: Hello, Linux     (variable should expand)
# Task 3: Print exactly: It costs ₹500 for "Linux" course
# Task 4: Print exactly: The date is <actual date> and user is <actual user>
# Task 5: Print exactly: She said 'I love Linux!'
# Task 6: Print exactly: Path is $HOME/projects (literal $HOME, not expanded)
# Task 7: Print the value of $HOME (expanded) followed by /projects
#
# Hint: Choose between "", '', and escape characters carefully
# -----------------------------------------------------------------------------

echo "========================================"
echo "Exercise 10: Quote Challenge"
echo "========================================"

name="Linux"
price=500

# Task 1: Print exactly: Hello, $name
# YOUR CODE HERE

# Task 2: Print exactly: Hello, Linux
# YOUR CODE HERE

# Task 3: Print exactly: It costs ₹500 for "Linux" course
# YOUR CODE HERE

# Task 4: Print exactly: The date is <actual date> and user is <actual user>
# YOUR CODE HERE

# Task 5: Print exactly: She said 'I love Linux!'
# YOUR CODE HERE

# Task 6: Print exactly: Path is $HOME/projects
# YOUR CODE HERE

# Task 7: Print the expanded $HOME followed by /projects
# YOUR CODE HERE

echo ""

echo "========================================"
echo "Great job! Check solutions.sh when done."
echo "========================================"
