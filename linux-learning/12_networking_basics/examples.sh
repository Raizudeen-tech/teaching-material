#!/bin/bash
# =============================================================================
# Phase 12: Networking Basics — Examples
# =============================================================================
# This file demonstrates:
#   - Pinging hosts
#   - Downloading files (curl, wget)
#   - Checking IP addresses
# =============================================================================

PLAYGROUND="phase12_playground"
mkdir -p "$PLAYGROUND"
cd "$PLAYGROUND" || exit

# -----------------------------------------------------------------------------
# Example 1: Checking IP Address (ip addr)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 1: Checking your IP"
echo "========================================"
echo "Running 'ip addr' to see network interfaces:"
echo "(Look for 'inet' to see the IPv4 addresses)"
ip addr | grep inet
echo ""

# -----------------------------------------------------------------------------
# Example 2: Ping
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 2: Testing Connectivity (ping)"
echo "========================================"
echo "Pinging localhost (your own machine) 3 times:"
ping -c 3 127.0.0.1
echo ""

# -----------------------------------------------------------------------------
# Example 3: Downloading with wget
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 3: Downloading (wget)"
echo "========================================"
echo "Downloading a small dummy text file from the internet..."
wget -q -O dummy.txt https://raw.githubusercontent.com/torvalds/linux/master/README

if [ -f dummy.txt ]; then
    echo "Download successful! First 3 lines:"
    head -n 3 dummy.txt
else
    echo "Download failed. Are you connected to the internet?"
fi
echo ""

# -----------------------------------------------------------------------------
# Example 4: Downloading with curl
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 4: Downloading (curl)"
echo "========================================"
echo "Fetching the HTTP headers of google.com to see server info:"
curl -I -s https://google.com | grep "Server\|Date"
echo ""

# -----------------------------------------------------------------------------
# Example 5: DNS Lookup (nslookup)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 5: DNS Lookup"
echo "========================================"
echo "What is the IP address of google.com?"
# We use 'host' here because it's usually installed by default, 
# unlike nslookup which sometimes requires the bind-utils package.
host google.com || ping -c 1 google.com
echo ""

# -----------------------------------------------------------------------------
# Example 6: Checking Hostname
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 6: Hostname"
echo "========================================"
echo "What is the name of THIS computer?"
hostname
echo ""

# Cleanup
cd ..
rm -rf "$PLAYGROUND"

# =============================================================================
# 🎉 Congratulations! You've learned how to interact with the network!
# =============================================================================
