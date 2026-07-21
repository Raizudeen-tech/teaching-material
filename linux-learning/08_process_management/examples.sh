#!/bin/bash
# =============================================================================
# Phase 8: Process Management — Examples
# =============================================================================
# This file demonstrates:
#   - Starting processes in the background
#   - Viewing processes (ps)
#   - Managing jobs (jobs, fg, bg)
#   - Killing processes
# =============================================================================

echo "Starting Process Management Examples..."
echo ""

# -----------------------------------------------------------------------------
# Example 1: Foreground vs Background
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 1: Background Processes (&)"
echo "========================================"
echo "Starting a 10-second sleep process in the BACKGROUND..."
sleep 10 &
echo "Notice how the terminal returned immediately!"
echo "You can still type commands while it sleeps."
echo ""

# -----------------------------------------------------------------------------
# Example 2: Viewing Processes
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 2: Viewing Processes (ps)"
echo "========================================"
echo "Let's see the processes attached to this terminal:"
ps
echo ""

echo "Let's find our sleep process specifically:"
ps aux | grep "sleep" | grep -v "grep"
echo ""

# -----------------------------------------------------------------------------
# Example 3: Job Control
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 3: Job Control"
echo "========================================"
echo "Starting a few more background jobs..."
sleep 30 &
sleep 45 &
echo "Listing jobs:"
jobs
echo ""
echo "Note: I won't bring them to the foreground here (fg %1) because"
echo "it would pause this script!"
echo ""

# -----------------------------------------------------------------------------
# Example 4: Killing Processes
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 4: Killing Processes"
echo "========================================"
echo "Killing all those sleep commands we just started..."
killall sleep 2>/dev/null
echo "Checking jobs again:"
jobs
echo "(They should be Terminated or empty)"
echo ""

# -----------------------------------------------------------------------------
# Example 5: Finding Process IDs (pgrep)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 5: Finding PIDs"
echo "========================================"
# Start a specific process we can find easily
sleep 999 &
echo "The sleep process was started in the background."
echo "Finding its PID using pgrep:"
pgrep sleep
echo ""
echo "Now killing it gracefully using pkill..."
pkill sleep
echo ""

# =============================================================================
# 🎉 Congratulations! You've learned how to wrangle processes!
# (Note: Interactive commands like 'top' and 'Ctrl+Z' can't easily be shown
# in a script, so try them manually in your terminal!)
# =============================================================================
