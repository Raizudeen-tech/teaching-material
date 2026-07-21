#!/bin/bash
# =============================================================================
# Phase 14: System Administration Essentials — Examples
# =============================================================================
# This file demonstrates:
#   - Checking system status (uptime, free, lscpu)
#   - Managing services (systemctl)
#   - Viewing logs (journalctl)
#   - Understanding cron syntax
# =============================================================================

# -----------------------------------------------------------------------------
# Example 1: System Status
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 1: Checking System Status"
echo "========================================"
echo "How long has the system been running?"
uptime
echo ""
echo "How much memory (RAM) is free? (human readable)"
free -h
echo ""

# -----------------------------------------------------------------------------
# Example 2: Hardware Info
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 2: Hardware Info"
echo "========================================"
echo "CPU Information (just the first few lines):"
lscpu | head -n 10
echo ""
echo "USB Devices attached:"
lsusb
echo ""

# -----------------------------------------------------------------------------
# Example 3: Services (systemctl)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 3: Managing Services (systemctl)"
echo "========================================"
echo "Checking the status of the SSH service (sshd):"
systemctl status sshd --no-pager | head -n 5
echo ""
echo "(Note: To start/stop services, you need sudo)"
echo "sudo systemctl restart sshd"
echo ""

# -----------------------------------------------------------------------------
# Example 4: System Logs (journalctl)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 4: Viewing Logs (journalctl)"
echo "========================================"
echo "Viewing the last 5 log entries for the SSH service:"
journalctl -u sshd -n 5 --no-pager
echo ""
echo "Viewing errors (priority 3 or higher) since yesterday:"
journalctl -p 3 --since yesterday -n 5 --no-pager 2>/dev/null || echo "No errors or permission denied"
echo ""

# -----------------------------------------------------------------------------
# Example 5: Traditional Log Files
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 5: Traditional Logs (/var/log)"
echo "========================================"
echo "Checking the system log (syslog or messages):"
tail -n 5 /var/log/syslog 2>/dev/null || tail -n 5 /var/log/messages 2>/dev/null
echo ""

# -----------------------------------------------------------------------------
# Example 6: Cron Jobs (Automation)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 6: Cron Job Syntax"
echo "========================================"
echo "Cron syntax: Minute Hour Day Month Weekday Command"
echo "Example 1: Run every day at 2:30 AM"
echo "30 2 * * * /path/to/backup.sh"
echo ""
echo "Example 2: Run every 5 minutes"
echo "*/5 * * * * /path/to/check_health.sh"
echo ""
echo "To edit your cron jobs, run: crontab -e"
echo ""

# =============================================================================
# 🎉 Congratulations! You've learned how to monitor and automate the system!
# =============================================================================
