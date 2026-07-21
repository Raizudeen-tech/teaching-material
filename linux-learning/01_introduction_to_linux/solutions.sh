#!/bin/bash
# =============================================================================
# Phase 1: Introduction to Linux & The Terminal — Solutions
# =============================================================================
# These are sample solutions. Your answers may differ and still be correct!
# There are often multiple ways to accomplish a task in Linux.
# =============================================================================


# -----------------------------------------------------------------------------
# Exercise 1: Say Hello!
# -----------------------------------------------------------------------------
echo "Hello, Linux!"

# Alternative: Using single quotes
# echo 'Hello, Linux!'


# -----------------------------------------------------------------------------
# Exercise 2: Who Are You?
# -----------------------------------------------------------------------------
whoami

# Alternative: Using the $USER environment variable
# echo $USER

# Alternative: Using the id command
# id -un


# -----------------------------------------------------------------------------
# Exercise 3: Today's Date
# -----------------------------------------------------------------------------
date

# Alternative: More specific format
# date +"%c"


# -----------------------------------------------------------------------------
# Exercise 4: Personal Greeting
# -----------------------------------------------------------------------------
echo "Name: Priya"
echo "City: Mumbai"
echo "Language: Python"

# Alternative: Using echo -e with newlines (single command)
# echo -e "Name: Priya\nCity: Mumbai\nLanguage: Python"

# Alternative: Using a here-document
# cat << EOF
# Name: Priya
# City: Mumbai
# Language: Python
# EOF


# -----------------------------------------------------------------------------
# Exercise 5: Custom Date Format
# -----------------------------------------------------------------------------
date +"%d/%m/%Y"

# Alternative: With separating dashes
# date +"%d-%m-%Y"

# Alternative: Storing in a variable first
# TODAY=$(date +"%d/%m/%Y")
# echo "$TODAY"


# -----------------------------------------------------------------------------
# Exercise 6: System Info Display
# -----------------------------------------------------------------------------
echo "+-----------------------+"
echo "|    SYSTEM INFO CARD   |"
echo "+-----------------------+"
echo "| User: $(whoami)"
echo "| Host: $(hostname)"
echo "| OS:   $(uname)"
echo "+-----------------------+"

# Alternative: Using printf for more control
# printf "+-----------------------+\n"
# printf "|    SYSTEM INFO CARD   |\n"
# printf "+-----------------------+\n"
# printf "| User: %-15s|\n" "$(whoami)"
# printf "| Host: %-15s|\n" "$(hostname)"
# printf "| OS:   %-15s|\n" "$(uname)"
# printf "+-----------------------+\n"


# -----------------------------------------------------------------------------
# Exercise 7: Birthday Calendar
# -----------------------------------------------------------------------------
# Example: Born in March 1995
cal 3 1995

# Alternative: Born in August 2000
# cal 8 2000

# Alternative: See the whole year
# cal 1995


# -----------------------------------------------------------------------------
# Exercise 8: Formatted Output with Tabs
# -----------------------------------------------------------------------------
echo -e "Item\t\tPrice"
echo -e "----\t\t-----"
echo -e "Chai\t\t₹15"
echo -e "Samosa\t\t₹20"
echo -e "Biryani\t\t₹150"

# Alternative: Using printf for better alignment
# printf "%-15s %s\n" "Item" "Price"
# printf "%-15s %s\n" "----" "-----"
# printf "%-15s %s\n" "Chai" "₹15"
# printf "%-15s %s\n" "Samosa" "₹20"
# printf "%-15s %s\n" "Biryani" "₹150"


# -----------------------------------------------------------------------------
# Exercise 9: Full System Report
# -----------------------------------------------------------------------------
echo "============================================"
echo "         SYSTEM REPORT — GENERATED"
echo "============================================"
echo "User        : $(whoami)"
echo "Hostname    : $(hostname)"
echo "Date        : $(date +"%d-%m-%Y")"
echo "Time        : $(date +"%H:%M:%S")"
echo "OS          : $(uname -s)"
echo "Kernel      : $(uname -r)"
echo "Architecture: $(uname -m)"
echo "============================================"

# Alternative: Using a function (advanced)
# generate_report() {
#     echo "============================================"
#     echo "         SYSTEM REPORT — GENERATED"
#     echo "============================================"
#     printf "%-14s: %s\n" "User" "$(whoami)"
#     printf "%-14s: %s\n" "Hostname" "$(hostname)"
#     printf "%-14s: %s\n" "Date" "$(date +"%d-%m-%Y")"
#     printf "%-14s: %s\n" "Time" "$(date +"%H:%M:%S")"
#     printf "%-14s: %s\n" "OS" "$(uname -s)"
#     printf "%-14s: %s\n" "Kernel" "$(uname -r)"
#     printf "%-14s: %s\n" "Architecture" "$(uname -m)"
#     echo "============================================"
# }
# generate_report


# -----------------------------------------------------------------------------
# Exercise 10: History Detective
# -----------------------------------------------------------------------------
echo "=== History Investigation ==="
echo "Total commands in history:"
history | wc -l 2>/dev/null || echo "(History not available in script mode)"
echo ""
echo "Your last 5 commands were:"
history 5 2>/dev/null || echo "(Run 'history 5' directly in your terminal)"
echo ""
echo "Keep exploring!"

# Alternative: Using HISTFILE directly
# echo "=== History Investigation ==="
# echo "Total commands in history:"
# wc -l < "$HISTFILE" 2>/dev/null || echo "(HISTFILE not accessible)"
# echo ""
# echo "Your last 5 commands were:"
# tail -5 "$HISTFILE" 2>/dev/null || echo "(Try in your terminal directly)"
# echo ""
# echo "Keep exploring!"


# =============================================================================
# 🎉 Great job! Compare your solutions with these.
# Remember: if your output matches the expected output, your solution is correct
# even if it's different from what's shown here!
# =============================================================================
