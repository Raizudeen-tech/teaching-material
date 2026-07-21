#!/bin/bash
# =============================================================================
# Phase 16: Real-World Projects & Automation — Examples
# =============================================================================
# This file contains the complete solution for Project 1: System Health Monitor.
# Study this script to see how a professional shell script is structured.
# =============================================================================

# Project 1: System Health Monitor
# -----------------------------------------------------------------------------

# Define variables for our output file and visual separator
REPORT_FILE="health_report_$(date +%F).txt"
SEPARATOR="---------------------------------------------------"

# We use a function so we can easily output to both the screen and the file
generate_report() {
    echo "==================================================="
    echo "          SYSTEM HEALTH REPORT                     "
    echo "          Date: $(date)                            "
    echo "==================================================="
    echo ""

    echo "[1] SYSTEM UPTIME"
    echo "$SEPARATOR"
    uptime
    echo ""

    echo "[2] MEMORY USAGE"
    echo "$SEPARATOR"
    free -h
    echo ""

    echo "[3] DISK USAGE (Root Partition)"
    echo "$SEPARATOR"
    # We use grep to find the line starting with /dev/ or just matching /
    df -h | head -n 1
    df -h | grep "/$"
    echo ""

    echo "[4] TOP 3 CPU CONSUMING PROCESSES"
    echo "$SEPARATOR"
    # ps flags: e (every process), o (custom format: pid, user, cpu, command)
    # --sort=-%cpu sorts by CPU usage descending
    ps -eo pid,user,%cpu,command --sort=-%cpu | head -n 4
    echo ""

    echo "==================================================="
    echo "          REPORT COMPLETE                          "
    echo "==================================================="
}

# Now, we actually run the function!
# We use 'tee' to print it to the screen AND save it to the file at the same time.
echo "Generating report..."
generate_report | tee "$REPORT_FILE"

echo ""
echo "✅ Report successfully saved to: $REPORT_FILE"
echo ""

# =============================================================================
# Now it's your turn! Open exercises.sh to complete Projects 2, 3, 4, and 5.
# =============================================================================
