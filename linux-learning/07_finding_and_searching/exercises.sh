#!/bin/bash
# =============================================================================
# Phase 7: Finding & Searching — Exercises
# =============================================================================
# Complete each exercise below. Write your code/commands where it says 
# "YOUR CODE HERE".
#
# Run this file after completing each exercise to check your output!
# Command: bash exercises.sh
# =============================================================================

WORKSPACE="practice_workspace_p7"
mkdir -p "$WORKSPACE/config"
mkdir -p "$WORKSPACE/images"
cd "$WORKSPACE" || exit

# Create test data
echo "user=admin" > config/app.ini
echo "password=secret123" >> config/app.ini
echo "port=8080" >> config/app.ini

touch images/photo1.jpg images/photo2.jpg images/logo.png
touch config/database.conf config/server.conf

echo -e "ID,Name,Status\n1,Amit,Active\n2,Priya,Inactive\n3,Rahul,Active" > users.csv

echo "Ready to begin exercises inside '$WORKSPACE'..."
echo ""

# -----------------------------------------------------------------------------
# Exercise 1: Finding by Extension (Easy)
# -----------------------------------------------------------------------------
# Use 'find' to list all files ending in '.conf' anywhere in the current directory.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 2: Finding Directories (Easy)
# -----------------------------------------------------------------------------
# Use 'find' to list ONLY directories (not files) in the current directory.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 3: Basic Grep (Easy)
# -----------------------------------------------------------------------------
# Search the 'users.csv' file for the word "Active".

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 4: Case Insensitive Grep (Medium)
# -----------------------------------------------------------------------------
# Search the 'config/app.ini' file for the word "PASSWORD". 
# Ensure you use the flag that makes the search ignore uppercase/lowercase.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 5: Invert Grep (Medium)
# -----------------------------------------------------------------------------
# Print all lines from 'users.csv' that do NOT contain the word "Inactive".

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 6: Recursive Search (Medium)
# -----------------------------------------------------------------------------
# Use 'grep' recursively to find the word "admin" in ALL files 
# inside the current directory and its subdirectories.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 7: Regex Start (Hard)
# -----------------------------------------------------------------------------
# Use 'grep' and a regular expression to find lines in 'users.csv' 
# that BEGIN with the number "2".

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 8: Command Location (Easy)
# -----------------------------------------------------------------------------
# Use the 'which' command to find out where the 'grep' program 
# is stored on your system.

# YOUR CODE HERE


# =============================================================================
# Validation - Let's see how you did!
# =============================================================================
echo "========================================"
echo "🎉 Great job completing the exercises!"
echo "Check solutions.sh to compare your answers."
echo "========================================"

# Cleanup
cd ..
rm -rf "$WORKSPACE"
