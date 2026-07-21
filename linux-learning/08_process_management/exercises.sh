#!/bin/bash
# =============================================================================
# Phase 8: Process Management — Exercises
# =============================================================================
# Complete each exercise below. Write your code/commands where it says 
# "YOUR CODE HERE".
#
# Run this file after completing each exercise to check your output!
# Command: bash exercises.sh
# =============================================================================

# Setup: Start some processes for you to manage
sleep 1000 &
sleep 2000 &
sleep 3000 &

echo "========================================"
echo "Ready to begin exercises..."
echo "I have started three sleep commands in the background."
echo "========================================"
echo ""

# -----------------------------------------------------------------------------
# Exercise 1: Finding Processes (Easy)
# -----------------------------------------------------------------------------
# Write a command using 'pgrep' to find the Process IDs (PIDs) 
# of all running 'sleep' commands.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 2: Detailed Process View (Medium)
# -----------------------------------------------------------------------------
# Use 'ps aux' piped into 'grep' to find details about the 'sleep' 
# commands. (Bonus: Try to filter out the 'grep' command itself!)

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 3: Listing Jobs (Easy)
# -----------------------------------------------------------------------------
# Because this script started the sleep commands, they are 'jobs' 
# belonging to this script. Write the command to list all current jobs.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 4: Killing a specific process (Medium)
# -----------------------------------------------------------------------------
# This requires two steps (conceptually). 
# Imagine the PID of 'sleep 1000' is 12345.
# Write the command to kill it politely.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 5: Mass Murder (Hard)
# -----------------------------------------------------------------------------
# The 'sleep' commands are clogging up the system!
# Write a SINGLE command that will kill ALL processes named 'sleep'
# simultaneously.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 6: Interactive Knowledge (Manual)
# -----------------------------------------------------------------------------
# If you run a command like 'nano' or 'less', and want to pause it
# and put it in the background, what keyboard shortcut do you press?
# Write your answer in an echo statement below:

# YOUR CODE HERE
echo "The shortcut to pause a foreground task is: "


# =============================================================================
# Validation - Let's clean up!
# =============================================================================
echo "========================================"
echo "Cleaning up any remaining sleep processes..."
killall sleep 2>/dev/null
echo "🎉 Great job completing the exercises!"
echo "Check solutions.sh to compare your answers."
echo "========================================"
