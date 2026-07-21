#!/bin/bash
# =============================================================================
# Phase 1: Introduction to Linux & The Terminal — Exercises
# =============================================================================
# Complete each exercise below. Read the instructions in the comments,
# then write your code/commands where it says "YOUR CODE HERE".
#
# Run this file after completing each exercise to check your output!
# Command: bash exercises.sh
# =============================================================================


# -----------------------------------------------------------------------------
# Exercise 1: Say Hello! (Easy)
# -----------------------------------------------------------------------------
# Use the echo command to print "Hello, Linux!" to the screen.
#
# Expected output:
# Hello, Linux!

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 2: Who Are You? (Easy)
# -----------------------------------------------------------------------------
# Use the appropriate command to display your current username.
#
# Expected output (will vary):
# rahul

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 3: Today's Date (Easy)
# -----------------------------------------------------------------------------
# Display the current date and time using a single command.
#
# Expected output (will vary):
# Fri Jul 18 14:50:00 IST 2026

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 4: Personal Greeting (Easy)
# -----------------------------------------------------------------------------
# Use echo to print three lines:
#   1. Your name
#   2. Your city
#   3. Your favourite programming language
#
# Expected output (example):
# Name: Priya
# City: Mumbai
# Language: Python

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 5: Custom Date Format (Medium)
# -----------------------------------------------------------------------------
# Display today's date in the Indian format: DD/MM/YYYY
# Hint: Use the date command with format specifiers.
#       %d = day, %m = month, %Y = full year
#
# Expected output (will vary):
# 18/07/2026

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 6: System Info Display (Medium)
# -----------------------------------------------------------------------------
# Create a mini info card using echo and system commands.
# Use command substitution $(command) to embed command output inside echo.
# Your output should look like this:
#
# Expected output:
# +-----------------------+
# |    SYSTEM INFO CARD   |
# +-----------------------+
# | User: <your_username> |
# | Host: <your_hostname> |
# | OS:   <os_name>       |
# +-----------------------+
#
# Hint: $(whoami) inside an echo will print your username

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 7: Birthday Calendar (Medium)
# -----------------------------------------------------------------------------
# Display the calendar for the month and year you were born.
# For example, if you were born in March 1995, show that month.
#
# Expected output (example for March 1995):
#      March 1995
# Su Mo Tu We Th Fr Sa
#           1  2  3  4
#  5  6  7  8  9 10 11
# ...
#
# Hint: cal takes month and year as arguments

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 8: Formatted Output with Tabs (Medium)
# -----------------------------------------------------------------------------
# Using echo -e and \t (tab character), create a formatted table:
#
# Expected output:
# Item		Price
# ----		-----
# Chai		₹15
# Samosa		₹20
# Biryani	₹150
#
# Hint: Use echo -e to enable \t (tab) interpretation

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 9: Full System Report (Hard)
# -----------------------------------------------------------------------------
# Create a detailed system report that shows:
#   1. A decorative header using = signs
#   2. Current user (using whoami)
#   3. Hostname (using hostname)
#   4. Current date in DD-MM-YYYY format
#   5. Current time in HH:MM:SS format
#   6. Operating system (using uname)
#   7. Kernel version (using uname -r)
#   8. Architecture (using uname -m)
#   9. A decorative footer
#
# Use $(command) to embed command outputs inside echo statements.
#
# Expected output (example):
# ============================================
#          SYSTEM REPORT — GENERATED
# ============================================
# User        : rahul
# Hostname    : ubuntu-laptop
# Date        : 18-07-2026
# Time        : 14:50:00
# OS          : Linux
# Kernel      : 6.8.0-45-generic
# Architecture: x86_64
# ============================================

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 10: History Detective (Hard)
# -----------------------------------------------------------------------------
# Write commands that do ALL of the following:
#   1. Print "=== History Investigation ===" as a header
#   2. Show the total number of commands in your history
#      Hint: Use history | wc -l (wc -l counts lines)
#   3. Print "Your last 5 commands were:"
#   4. Show only the last 5 commands from your history
#      Hint: history 5 OR history | tail -5
#   5. Print a closing message: "Keep exploring!"
#
# Note: history may show limited results when run from a script.
# For the best results, try these commands in your terminal directly.

# YOUR CODE HERE


# =============================================================================
# 🎉 Great job completing the exercises!
# Run this file to verify your output: bash exercises.sh
# Then check solutions.sh to compare your answers.
# =============================================================================
