#!/bin/bash
# =============================================================================
# Phase 1: Introduction to Linux & The Terminal — Examples
# =============================================================================
# This file demonstrates the first Linux commands you'll ever use:
#   - Identity commands (whoami, hostname)
#   - Date and calendar (date, cal)
#   - Printing text (echo)
#   - System info (uname)
#   - Housekeeping (clear, history)
#
# Run this file:  bash examples.sh
# =============================================================================


# -----------------------------------------------------------------------------
# Example 1: Who Am I? — Your Username
# -----------------------------------------------------------------------------
# The whoami command tells you which user is currently logged in.
# This is useful when working on shared servers or switching users.

echo "========================================"
echo "Example 1: Who Am I?"
echo "========================================"
echo "Your username is:"
whoami
echo ""


# -----------------------------------------------------------------------------
# Example 2: What's the Date and Time?
# -----------------------------------------------------------------------------
# The date command shows the current date and time.
# By default, it shows the full date with timezone info.

echo "========================================"
echo "Example 2: Current Date and Time"
echo "========================================"
echo "Full date and time:"
date
echo ""
echo "Just the date (DD-MM-YYYY format):"
date +"%d-%m-%Y"
echo ""
echo "Just the time (HH:MM:SS format):"
date +"%H:%M:%S"
echo ""
echo "Day of the week:"
date +"%A"
echo ""


# -----------------------------------------------------------------------------
# Example 3: Calendar — See the Month at a Glance
# -----------------------------------------------------------------------------
# The cal command displays a calendar.
# By default, it shows the current month with today highlighted.

echo "========================================"
echo "Example 3: Calendar"
echo "========================================"
echo "This month's calendar:"
cal
echo ""
echo "Calendar for January 2026:"
cal 1 2026
echo ""


# -----------------------------------------------------------------------------
# Example 4: Echo — Make the Terminal Talk!
# -----------------------------------------------------------------------------
# The echo command prints whatever you give it to the screen.
# Think of it like print() in Python — it displays text.

echo "========================================"
echo "Example 4: Echo — Printing Text"
echo "========================================"
echo "Hello, World!"
echo "Namaste! Welcome to Linux."
echo "My name is Rahul and I love Linux!"
echo ""

# You can print numbers too
echo "The answer to life, the universe, and everything is: 42"
echo ""


# -----------------------------------------------------------------------------
# Example 5: Echo — Special Characters and Formatting
# -----------------------------------------------------------------------------
# Using the -e flag with echo enables special characters:
#   \n = new line, \t = tab, \\ = backslash

echo "========================================"
echo "Example 5: Echo with Special Characters"
echo "========================================"
echo -e "Line 1\nLine 2\nLine 3"
echo ""
echo -e "Name:\tRahul"
echo -e "City:\tBengaluru"
echo -e "Role:\tDeveloper"
echo ""

# Echo without a newline at the end (using -n flag)
echo -n "Loading"
echo -n "..."
echo -n "Done!"
echo ""   # This adds the final newline
echo ""


# -----------------------------------------------------------------------------
# Example 6: Hostname — Your Computer's Name
# -----------------------------------------------------------------------------
# Every computer on a network has a name called a hostname.
# This is what appears in your terminal prompt before the colon.

echo "========================================"
echo "Example 6: Your Computer's Hostname"
echo "========================================"
echo "Your computer's name is:"
hostname
echo ""


# -----------------------------------------------------------------------------
# Example 7: System Information — uname
# -----------------------------------------------------------------------------
# The uname command displays system information.
# Different flags reveal different details about your system.

echo "========================================"
echo "Example 7: System Information (uname)"
echo "========================================"
echo "Operating system name:"
uname
echo ""
echo "Kernel version:"
uname -r
echo ""
echo "Machine hardware name:"
uname -m
echo ""
echo "All system info at once:"
uname -a
echo ""


# -----------------------------------------------------------------------------
# Example 8: Command History
# -----------------------------------------------------------------------------
# The history command shows all the commands you've typed in the past.
# Each command gets a number — you can re-run commands by their number!

echo "========================================"
echo "Example 8: Command History"
echo "========================================"
echo "Your last 10 commands:"
history 10 2>/dev/null || echo "(History may not be available when running from a script)"
echo ""
echo "Tip: Press the Up Arrow key in your terminal to cycle through"
echo "     previous commands. Press Ctrl+R to search your history!"
echo ""


# -----------------------------------------------------------------------------
# Example 9: Combining Commands — Building a System Report
# -----------------------------------------------------------------------------
# You can run multiple commands to gather information about your system.
# This is like building a mini report!

echo "========================================"
echo "Example 9: Mini System Report"
echo "========================================"
echo "========== SYSTEM REPORT =========="
echo "User     : $(whoami)"
echo "Hostname : $(hostname)"
echo "Date     : $(date +"%d-%m-%Y")"
echo "Time     : $(date +"%H:%M:%S")"
echo "OS       : $(uname -s)"
echo "Kernel   : $(uname -r)"
echo "Arch     : $(uname -m)"
echo "==================================="
echo ""


# -----------------------------------------------------------------------------
# Example 10: Using Variables with Echo (Sneak Peek!)
# -----------------------------------------------------------------------------
# Variables let you store values and reuse them.
# We'll cover these in detail later, but here's a taste!

echo "========================================"
echo "Example 10: Variables (Sneak Peek!)"
echo "========================================"
NAME="Priya"
CITY="Chennai"
echo "Hello, my name is $NAME"
echo "I live in $CITY"
echo "Welcome to the world of Linux, $NAME!"
echo ""


# -----------------------------------------------------------------------------
# Example 11: Getting Help — The man and --help Commands
# -----------------------------------------------------------------------------
# Almost every Linux command has a manual (man page) and a --help flag.
# These are your best friends when learning new commands!

echo "========================================"
echo "Example 11: Getting Help"
echo "========================================"
echo "Using --help flag (short help):"
echo "(Showing first 5 lines of 'date --help')"
date --help 2>&1 | head -5
echo ""
echo "Tip: For the full manual, try: man date"
echo "     Press 'q' to quit the manual viewer."
echo ""


# -----------------------------------------------------------------------------
# Example 12: Fun with cal — Exploring Different Months and Years
# -----------------------------------------------------------------------------
# The cal command is more versatile than you might think!

echo "========================================"
echo "Example 12: Fun with cal"
echo "========================================"
echo "Calendar for the month you were born (say August 2000):"
cal 8 2000
echo ""
echo "Indian Republic Day month — January 2026:"
cal 1 2026
echo ""
echo "Tip: Try 'cal -3' in your terminal to see previous, current,"
echo "     and next month side by side!"
echo ""


# =============================================================================
# 🎉 Congratulations! You've seen the basic Linux commands in action!
# Now open YOUR terminal and try these commands yourself.
# Remember: experimentation is the best way to learn!
# =============================================================================
