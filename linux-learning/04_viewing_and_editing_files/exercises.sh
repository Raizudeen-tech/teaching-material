#!/bin/bash
# =============================================================================
# Phase 4: Viewing & Editing Files — Exercises
# =============================================================================
# Complete each exercise below. Write your code/commands where it says 
# "YOUR CODE HERE".
#
# Run this file after completing each exercise to check your output!
# Command: bash exercises.sh
# =============================================================================

# Setup workspace
WORKSPACE="practice_workspace_p4"
mkdir -p "$WORKSPACE"
cd "$WORKSPACE" || exit

# Create a sample dictionary file for the exercises
echo -e "apple\nbanana\ncarrot\ndog\nelephant\nfrog\ngiraffe\nhippo\niguana\njaguar\nkangaroo\nlion\nmonkey\nnewt\nostrich\npenguin\nquail\nrabbit\nsnake\ntiger\numbrella bird\nvulture\nwalrus\nx-ray tetra\nyak\nzebra" > dictionary.txt

# Create a messy file with duplicates
echo -e "red\nblue\ngreen\nred\nyellow\nblue\nred\npurple" > colors.txt

# Create a CSV
echo -e "ID:Name:Role\n1:Alice:Admin\n2:Bob:User\n3:Charlie:Moderator" > users.csv

echo "Ready to begin exercises inside '$WORKSPACE'..."
echo ""

# -----------------------------------------------------------------------------
# Exercise 1: Quick Viewing (Easy)
# -----------------------------------------------------------------------------
# Display the first 5 lines of the 'dictionary.txt' file.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 2: Quick Viewing End (Easy)
# -----------------------------------------------------------------------------
# Display the last 3 lines of the 'dictionary.txt' file.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 3: Counting (Easy)
# -----------------------------------------------------------------------------
# Count exactly how many words are in the 'dictionary.txt' file.
# Output should just show the word count (and filename).

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 4: Sorting (Medium)
# -----------------------------------------------------------------------------
# Sort the 'colors.txt' file alphabetically and display the output.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 5: Uniqueness (Medium)
# -----------------------------------------------------------------------------
# The 'colors.txt' file has duplicates. 
# Write a command (using a pipe '|') to display an alphabetically 
# sorted list of colors with all duplicates removed.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 6: Cutting Columns (Hard)
# -----------------------------------------------------------------------------
# The 'users.csv' file separates columns using a colon ':'.
# Use the 'cut' command to extract ONLY the Names (the 2nd column)
# from the file.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 7: Text Editor Knowledge (Manual)
# -----------------------------------------------------------------------------
# You can't easily automate this one in a script, so just read it!
# If you are in 'vim' and want to save your file and quit, what do you type?
#
# Write your answer in an echo statement below:

# YOUR CODE HERE
echo "My vim save-and-quit command is: "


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
