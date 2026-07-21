#!/bin/bash
# =============================================================================
# Phase 6: Input/Output Redirection & Pipes — Exercises
# =============================================================================
# Complete each exercise below. Write your code/commands where it says 
# "YOUR CODE HERE".
#
# Run this file after completing each exercise to check your output!
# Command: bash exercises.sh
# =============================================================================

WORKSPACE="practice_workspace_p6"
mkdir -p "$WORKSPACE"
cd "$WORKSPACE" || exit

# Create some test data
echo -e "error: disk full\nwarning: high memory\nerror: CPU hot\ninfo: system stable" > system.log
echo -e "Rahul\nPriya\nAmit\nSneha\nVikram" > users.txt

echo "Ready to begin exercises inside '$WORKSPACE'..."
echo ""

# -----------------------------------------------------------------------------
# Exercise 1: Redirect Output (Easy)
# -----------------------------------------------------------------------------
# Write a command that uses 'echo' to print "Linux is awesome!" 
# and redirects that output to create a new file called 'opinion.txt'.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 2: Append Output (Easy)
# -----------------------------------------------------------------------------
# Now, append the text "And pipes are cool too." to the 'opinion.txt' file.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 3: Simple Pipe (Medium)
# -----------------------------------------------------------------------------
# Use 'cat' to output the contents of 'users.txt', and pipe that output 
# into the 'sort' command to display the names alphabetically.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 4: Filtering with Grep (Medium)
# -----------------------------------------------------------------------------
# Use 'cat' on 'system.log', pipe it into 'grep', and search ONLY 
# for lines containing the word "error".

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 5: Counting the Filtered Output (Hard)
# -----------------------------------------------------------------------------
# Build on Exercise 4. Add another pipe to count HOW MANY errors there are.
# (Hint: pipe the grep results into wc -l)

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 6: The Black Hole (Hard)
# -----------------------------------------------------------------------------
# Try to run: ls /fake_directory
# It will produce an error. Modify that command so the error is sent 
# to /dev/null (so nothing prints on the screen).

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 7: AND Chaining (Hard)
# -----------------------------------------------------------------------------
# Write a chained command using '&&' that creates a directory called 'new_dir',
# AND THEN (if successful) prints "Directory created!".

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
