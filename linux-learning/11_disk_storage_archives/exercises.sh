#!/bin/bash
# =============================================================================
# Phase 11: Disk, Storage & Archives — Exercises
# =============================================================================
# Complete each exercise below. Write your code/commands where it says 
# "YOUR CODE HERE".
#
# Run this file after completing each exercise to check your output!
# Command: bash exercises.sh
# =============================================================================

WORKSPACE="practice_workspace_p11"
mkdir -p "$WORKSPACE/photos"
cd "$WORKSPACE" || exit

# Create some test files
for i in {1..5}; do
    echo "This is photo number $i" > "photos/pic_$i.jpg"
done

echo "Ready to begin exercises inside '$WORKSPACE'..."
echo ""

# -----------------------------------------------------------------------------
# Exercise 1: Disk Free (Easy)
# -----------------------------------------------------------------------------
# Write a command to display the disk space on your system in 
# a "human readable" format.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 2: Folder Size (Easy)
# -----------------------------------------------------------------------------
# Write a command to show ONLY the total summary size of the 
# 'photos' directory in a human readable format.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 3: Create an Archive (Medium)
# -----------------------------------------------------------------------------
# Write a command using 'tar' to bundle the 'photos' directory into a 
# single file called 'my_photos.tar'. (Do not compress it yet).

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 4: Compress it (Medium)
# -----------------------------------------------------------------------------
# Write a command to compress 'my_photos.tar' using 'gzip'.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 5: The One-Liner (Hard)
# -----------------------------------------------------------------------------
# The 'photos' directory changed. Write a SINGLE 'tar' command that 
# creates a new archive called 'photos_v2.tar.gz' which is both 
# bundled and compressed in one step.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 6: List contents (Hard)
# -----------------------------------------------------------------------------
# Write a command to view the contents (list the files inside) of 
# 'photos_v2.tar.gz' WITHOUT extracting it.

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
