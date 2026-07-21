#!/bin/bash
# =============================================================================
# Phase 16: Real-World Projects & Automation — Exercises
# =============================================================================
# Complete Projects 2-5 below. Write your code where it says "YOUR CODE HERE".
#
# Run this file to test your scripts: bash exercises.sh
# =============================================================================

# -----------------------------------------------------------------------------
# Setup for the exercises (Do not modify)
# -----------------------------------------------------------------------------
WORKSPACE="projects_workspace"
mkdir -p "$WORKSPACE/source_data"
echo "Dummy data" > "$WORKSPACE/source_data/file1.txt"
echo "More data" > "$WORKSPACE/source_data/file2.txt"

cat << 'EOF' > "$WORKSPACE/auth.log"
Oct 15 10:01:23 server sshd[123]: Accepted password for admin from 192.168.1.50 port 50123 ssh2
Oct 15 10:05:12 server sshd[124]: Failed password for root from 10.0.0.99 port 44321 ssh2
Oct 15 10:05:14 server sshd[124]: Failed password for root from 10.0.0.99 port 44321 ssh2
Oct 15 10:08:45 server sshd[125]: Failed password for invalid user admin from 8.8.8.8 port 33211 ssh2
Oct 15 10:12:00 server sshd[126]: Accepted password for rahul from 192.168.1.10 port 54321 ssh2
EOF

cd "$WORKSPACE" || exit
echo "Workspace ready. Starting projects..."
echo "========================================"
echo ""


# =============================================================================
# Project 2: Automated Backup Script
# =============================================================================
echo "--- Running Project 2: Automated Backup ---"
# Write a script that backs up 'source_data' to a compressed tarball.
# The filename should include today's date (e.g., backup_2026-07-15.tar.gz).

SOURCE_DIR="source_data"
# YOUR CODE HERE


# =============================================================================
# Project 3: Log Analyzer
# =============================================================================
echo -e "\n--- Running Project 3: Log Analyzer ---"
# We provided a file called 'auth.log'.
# 1. Count total failed login attempts.
# 2. Extract the IP addresses of the failed attempts, sort them, and count 
#    how many times each IP failed.

LOG_FILE="auth.log"
# YOUR CODE HERE


# =============================================================================
# Project 4: User Management Menu
# =============================================================================
echo -e "\n--- Running Project 4: User Management Menu ---"
# Uncomment the code block below and complete it. We commented it out so it
# doesn't pause the script while you are working on the other projects.

# YOUR CODE HERE (Uncomment and complete)
# while true; do
#     echo "1. Add User"
#     echo "2. List Users"
#     echo "3. Exit"
#     read -p "Choose an option: " OPTION
#
#     case $OPTION in
#         1)
#             read -p "Enter username to add: " NEW_USER
#             echo "Simulating adding user: $NEW_USER"
#             ;;
#         2)
#             echo "System Users:"
#             # Add command to extract just usernames from /etc/passwd here
#             ;;
#         3)
#             echo "Exiting..."
#             break
#             ;;
#         *)
#             echo "Invalid option."
#             ;;
#     esac
# done


# =============================================================================
# Project 5: Server Health Checker
# =============================================================================
echo -e "\n--- Running Project 5: Server Health Checker ---"
# Loop through the array of SERVERS. Ping each one exactly once.
# If it succeeds, print "[ONLINE] Server".
# If it fails, print "[OFFLINE] Server" and save it to 'offline.log'.

SERVERS=("google.com" "localhost" "this-website-is-fake-12345.com")
# YOUR CODE HERE


# =============================================================================
# Cleanup
# =============================================================================
cd ..
rm -rf "$WORKSPACE"
echo -e "\nProjects complete!"
