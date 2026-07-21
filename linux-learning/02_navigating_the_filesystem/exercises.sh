#!/bin/bash
# =============================================================================
# Phase 2: Navigating the File System — Exercises
# =============================================================================
# Complete each exercise below. Read the instructions in the comments,
# then write your code/commands where it says "YOUR CODE HERE".
#
# Run this file after completing each exercise to check your output!
# Command: bash exercises.sh
# =============================================================================


# Set up a temporary workspace for exercises
WORK_DIR=$(mktemp -d /tmp/linux_nav_exercises_XXXXXX)
mkdir -p "$WORK_DIR/home/priya/Documents/college/semester1"
mkdir -p "$WORK_DIR/home/priya/Documents/college/semester2"
mkdir -p "$WORK_DIR/home/priya/Documents/personal"
mkdir -p "$WORK_DIR/home/priya/Downloads"
mkdir -p "$WORK_DIR/home/priya/Pictures/wedding"
mkdir -p "$WORK_DIR/home/priya/Pictures/trip_goa"
mkdir -p "$WORK_DIR/home/priya/Music/bollywood"
mkdir -p "$WORK_DIR/home/priya/.config"
echo "Assignment 1" > "$WORK_DIR/home/priya/Documents/college/semester1/math.txt"
echo "Assignment 2" > "$WORK_DIR/home/priya/Documents/college/semester1/physics.txt"
echo "Lab report" > "$WORK_DIR/home/priya/Documents/college/semester2/chemistry.txt"
echo "My diary" > "$WORK_DIR/home/priya/Documents/personal/diary.txt"
echo "Shopping list" > "$WORK_DIR/home/priya/Documents/personal/shopping.txt"
echo "Vacation" > "$WORK_DIR/home/priya/Pictures/trip_goa/beach.jpg"
echo "Party" > "$WORK_DIR/home/priya/Pictures/wedding/ceremony.jpg"
echo "Song data" > "$WORK_DIR/home/priya/Music/bollywood/song1.mp3"
echo "App config" > "$WORK_DIR/home/priya/.config/settings.conf"
echo "hidden file" > "$WORK_DIR/home/priya/.bashrc"

echo "Exercise workspace created at: $WORK_DIR"
echo "Imagine this is Priya's computer filesystem!"
echo ""


# -----------------------------------------------------------------------------
# Exercise 1: Where Am I? (Easy)
# -----------------------------------------------------------------------------
# Print your current working directory.
#
# Expected output (will vary):
# /home/your_username/...

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 2: What's in Priya's Home? (Easy)
# -----------------------------------------------------------------------------
# List the contents of Priya's home directory.
# Use the path: $WORK_DIR/home/priya
#
# Expected output:
# Documents  Downloads  Music  Pictures

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 3: Show Hidden Files (Easy)
# -----------------------------------------------------------------------------
# List ALL files in Priya's home directory, including hidden files.
# Hidden files start with a dot (.)
#
# Expected output should include:
# .  ..  .bashrc  .config  Documents  Downloads  Music  Pictures

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 4: Detailed Listing (Easy)
# -----------------------------------------------------------------------------
# Show a detailed (long format) listing of Priya's Documents directory.
# Include human-readable file sizes.
#
# Hint: Combine the -l and -h flags

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 5: Navigate with cd (Medium)
# -----------------------------------------------------------------------------
# Starting from Priya's home directory, navigate to the semester1 directory
# using a RELATIVE path (not absolute). Then print the working directory
# to confirm you're in the right place.
#
# Steps:
#   1. cd into $WORK_DIR/home/priya first
#   2. Then use a relative path to get to Documents/college/semester1
#   3. Print the working directory
#
# Expected output (last line):
# .../home/priya/Documents/college/semester1

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 6: Go Up and Around (Medium)
# -----------------------------------------------------------------------------
# Starting from semester1 directory, navigate to the Pictures/trip_goa
# directory using ONLY relative paths (use .. to go up).
#
# Steps:
#   1. cd into $WORK_DIR/home/priya/Documents/college/semester1
#   2. Navigate to Pictures/trip_goa using .. (going up first, then down)
#   3. List the files there
#   4. Print the working directory to confirm
#
# Hint: You need to go up 3 levels (semester1 → college → Documents → priya)
#       then down into Pictures/trip_goa

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 7: Recursive Listing (Medium)
# -----------------------------------------------------------------------------
# Show a recursive listing of everything inside Priya's Documents directory.
# This should show all subdirectories and their contents.
#
# Hint: Use the -R flag with ls

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 8: Sort by Time (Medium)
# -----------------------------------------------------------------------------
# First, touch (update the timestamp of) the file diary.txt in personal folder.
# Then list the contents of the Documents/personal directory sorted by
# modification time, with the newest file first.
#
# Hint: touch updates a file's timestamp. Use ls -lt to sort by time.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 9: Tree View (Hard)
# -----------------------------------------------------------------------------
# If tree is installed, show the directory structure of Priya's home
# limited to 2 levels deep.
# If tree is NOT installed, use ls -R as a fallback.
#
# Hint: tree -L 2 limits depth to 2 levels
#       Use: if command -v tree &> /dev/null; then ... else ... fi

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 10: Full Navigation Challenge (Hard)
# -----------------------------------------------------------------------------
# Complete this navigation challenge. After each step, echo the step
# number and your current location using pwd.
#
# Steps:
#   1. Start at Priya's home directory
#   2. Navigate to Documents/college/semester2 (relative path)
#   3. Go back to home using ~ shortcut (use $WORK_DIR/home/priya instead)
#   4. Navigate to Music/bollywood (relative path)
#   5. Go up two directories to home (using ../..)
#   6. Navigate to Pictures/wedding using ABSOLUTE path
#   7. List the files in wedding directory
#
# After each cd, echo: "Step N: $(pwd)"

# YOUR CODE HERE


# Clean up
rm -rf "$WORK_DIR"
echo ""
echo "========================================"
echo "Exercise workspace cleaned up!"
echo "========================================"


# =============================================================================
# 🎉 Great job completing the exercises!
# Run this file to verify your output: bash exercises.sh
# Then check solutions.sh to compare your answers.
# =============================================================================
