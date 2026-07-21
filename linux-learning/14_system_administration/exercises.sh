#!/bin/bash
# =============================================================================
# Phase 14: System Administration Essentials — Exercises
# =============================================================================
# Complete each exercise below. Write your code/commands where it says 
# "YOUR CODE HERE".
#
# Run this file after completing each exercise to check your output!
# Command: bash exercises.sh
# =============================================================================

echo "========================================"
echo "Starting Exercises..."
echo "========================================"
echo ""

# -----------------------------------------------------------------------------
# Exercise 1: System Memory (Easy)
# -----------------------------------------------------------------------------
# Write the command to display the system's memory (RAM) usage in a 
# human-readable format.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 2: System Uptime (Easy)
# -----------------------------------------------------------------------------
# Write the command to see how long the server has been running.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 3: Service Status (Medium)
# -----------------------------------------------------------------------------
# Write the 'systemctl' command to check the status of the 'cron' service.
# (Note: Don't use sudo here, status usually doesn't require it).

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 4: Viewing Logs (Medium)
# -----------------------------------------------------------------------------
# Use 'journalctl' to view the logs for the 'cron' unit (-u).
# (You might need to append '--no-pager' to stop it from trapping you in less)

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 5: Cron Syntax (Hard - Manual)
# -----------------------------------------------------------------------------
# Write a cron expression that runs a script at 5:00 PM (17:00) every Friday.
# Syntax reminder: Minute Hour Day Month Weekday
# Write your answer in the echo statement below:

# YOUR CODE HERE
echo "My cron expression is: "


# -----------------------------------------------------------------------------
# Exercise 6: System Reboot (Hard - Manual)
# -----------------------------------------------------------------------------
# DO NOT RUN THIS COMMAND! Just write it in the echo statement.
# What command would you use to reboot the system immediately?

# YOUR CODE HERE
echo "The command to reboot immediately is: "


# =============================================================================
# Validation - Let's see how you did!
# =============================================================================
echo "========================================"
echo "🎉 Great job completing the exercises!"
echo "Check solutions.sh to compare your answers."
echo "========================================"
