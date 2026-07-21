#!/bin/bash
# =============================================================================
# Phase 3: Working with Files & Directories — Exercises
# =============================================================================
# Complete each exercise below. Write your code/commands where it says 
# "YOUR CODE HERE".
#
# Run this file after completing each exercise to check your output!
# Command: bash exercises.sh
# =============================================================================

# Setup: We'll create a safe workspace for you to practice in
WORKSPACE="practice_workspace"
mkdir -p "$WORKSPACE"
cd "$WORKSPACE" || exit

echo "Ready to begin exercises inside '$WORKSPACE'..."
echo ""

# -----------------------------------------------------------------------------
# Exercise 1: File Creation (Easy)
# -----------------------------------------------------------------------------
# Create three empty files named: apple.txt, banana.txt, cherry.txt
#
# Expected output when we run 'ls' later:
# apple.txt  banana.txt  cherry.txt

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 2: Directory Creation (Easy)
# -----------------------------------------------------------------------------
# Create a directory named 'fruits'. Then, in a separate command, 
# create a nested directory structure: 'vehicles/cars/sports'
# (Hint: use the flag that creates parent directories)

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 3: Moving Files (Medium)
# -----------------------------------------------------------------------------
# Move 'apple.txt' and 'banana.txt' into the 'fruits' directory.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 4: Renaming Files (Medium)
# -----------------------------------------------------------------------------
# Rename 'cherry.txt' to 'strawberry.txt'. 
# Remember: In Linux, renaming is moving!

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 5: Copying (Medium)
# -----------------------------------------------------------------------------
# 1. Copy 'strawberry.txt' into the 'fruits' directory.
# 2. Copy the entire 'fruits' directory to a new directory called 'fruits_backup'.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 6: Wildcards (Hard)
# -----------------------------------------------------------------------------
# First, let's create some files for this exercise:
touch script1.sh script2.sh image1.png image2.png
# Now, write a single command to move ALL files ending in .sh into the 
# 'fruits' directory. (Don't move them one by one, use a wildcard!)

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 7: Symbolic Links (Hard)
# -----------------------------------------------------------------------------
# Create a symbolic link (shortcut) named 'fast_cars' that points to 
# the 'vehicles/cars/sports' directory.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 8: Deletion (Hard)
# -----------------------------------------------------------------------------
# 1. Delete the 'image1.png' file.
# 2. Delete the entire 'fruits_backup' directory and everything inside it.

# YOUR CODE HERE


# =============================================================================
# Validation - Let's see how you did!
# =============================================================================
echo "========================================"
echo "Final Workspace Contents:"
echo "========================================"
ls -R
echo ""
echo "========================================"
echo "🎉 Great job completing the exercises!"
echo "Check solutions.sh to compare your answers."
echo "========================================"

# We will leave the workspace folder here so you can inspect it.
# To clean it up later, run: cd .. && rm -rf practice_workspace
