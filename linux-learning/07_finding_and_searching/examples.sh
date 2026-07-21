#!/bin/bash
# =============================================================================
# Phase 7: Finding & Searching — Examples
# =============================================================================
# This file demonstrates:
#   - Finding files (find)
#   - Searching text (grep)
#   - Basic regex
#   - Locating commands (which)
# =============================================================================

PLAYGROUND="phase7_playground"
mkdir -p "$PLAYGROUND/logs"
mkdir -p "$PLAYGROUND/docs"
cd "$PLAYGROUND" || exit

# Setup some files
echo "Server started successfully." > logs/server.log
echo "ERROR: Database connection failed." >> logs/server.log
echo "Warning: Disk space low." >> logs/server.log
echo "ERROR: User login failed." >> logs/server.log
echo "System shutting down." >> logs/server.log

echo "Rahul's Resume" > docs/Rahul_Resume.txt
echo "Project plan for 2026" > docs/plan_2026.txt
echo "budget,1000" > docs/budget.csv

# -----------------------------------------------------------------------------
# Example 1: Finding by Name
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 1: Finding by Name (find)"
echo "========================================"
echo "Finding all files named 'server.log' in the current directory (.):"
find . -name "server.log"

echo "Finding all .txt files (remember quotes!):"
find . -name "*.txt"
echo ""

# -----------------------------------------------------------------------------
# Example 2: Finding by Type
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 2: Finding by Type"
echo "========================================"
echo "Finding all DIRECTORIES (-type d):"
find . -type d

echo "Finding all FILES (-type f) in the docs/ folder:"
find docs/ -type f
echo ""

# -----------------------------------------------------------------------------
# Example 3: Basic Grep
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 3: Basic Text Search (grep)"
echo "========================================"
echo "Searching for 'ERROR' in server.log:"
grep "ERROR" logs/server.log

echo "Searching case-insensitively for 'warning':"
grep -i "warning" logs/server.log
echo ""

# -----------------------------------------------------------------------------
# Example 4: Grep Options (-n, -v)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 4: Grep Options"
echo "========================================"
echo "Showing line numbers (-n):"
grep -n "ERROR" logs/server.log

echo "Inverting the match (show lines WITHOUT 'ERROR'):"
grep -v "ERROR" logs/server.log
echo ""

# -----------------------------------------------------------------------------
# Example 5: Recursive Grep (-r)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 5: Recursive Search"
echo "========================================"
echo "Searching all files in current directory for 'Rahul':"
grep -r "Rahul" .
echo ""

# -----------------------------------------------------------------------------
# Example 6: Basic Regex (^ and $)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 6: Basic Regex"
echo "========================================"
# Let's create a specific file for this
echo -e "apple\nbanana\ncherry\napricot\navocado\npineapple" > fruits.txt

echo "Words starting with 'a' (^a):"
grep "^a" fruits.txt

echo "Words ending with 'e' (e$):"
grep "e$" fruits.txt
echo ""

# -----------------------------------------------------------------------------
# Example 7: Locating Commands
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 7: Where are my commands?"
echo "========================================"
echo "Where does the 'ls' command live?"
which ls

echo "Is 'cd' an external program or built into bash?"
type cd
echo ""

# Cleanup
cd ..
rm -rf "$PLAYGROUND"

# =============================================================================
# 🎉 Congratulations! You've learned how to find anything in Linux!
# =============================================================================
