#!/bin/bash
# =============================================================================
# Phase 12: Networking Basics — Exercises
# =============================================================================
# Complete each exercise below. Write your code/commands where it says 
# "YOUR CODE HERE".
#
# Run this file after completing each exercise to check your output!
# Command: bash exercises.sh
# =============================================================================

WORKSPACE="practice_workspace_p12"
mkdir -p "$WORKSPACE"
cd "$WORKSPACE" || exit

echo "Ready to begin exercises inside '$WORKSPACE'..."
echo ""

# -----------------------------------------------------------------------------
# Exercise 1: Pinging (Easy)
# -----------------------------------------------------------------------------
# Write a command to 'ping' the website 'example.com', but make sure
# it stops automatically after exactly 5 pings.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 2: Downloading (Medium)
# -----------------------------------------------------------------------------
# Use 'wget' to download the following URL:
# https://raw.githubusercontent.com/torvalds/linux/master/Makefile
# But save it to your computer with the new name: 'linux_makefile.txt'

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 3: DNS Lookup (Medium)
# -----------------------------------------------------------------------------
# Use the 'host' or 'nslookup' command to find the IP address of 
# 'wikipedia.org'.

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 4: Reading HTTP Headers (Hard)
# -----------------------------------------------------------------------------
# Use 'curl' to fetch ONLY the HTTP headers (metadata) of 'https://github.com'.
# (Hint: use the -I flag)

# YOUR CODE HERE


# -----------------------------------------------------------------------------
# Exercise 5: Conceptual - SSH (Manual)
# -----------------------------------------------------------------------------
# If you have an account named 'admin' on a server with the IP '10.0.0.50',
# what exact command would you type to log into it securely?
# Write your answer in the echo statement below:

# YOUR CODE HERE
echo "My SSH command is: "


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
