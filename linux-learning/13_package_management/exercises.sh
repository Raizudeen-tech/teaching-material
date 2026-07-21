#!/bin/bash
# =============================================================================
# Phase 13: Package Management & Software — Exercises
# =============================================================================
# Complete each exercise by writing your commands where it says "YOUR CODE HERE".
# These exercises use read-only commands — no actual installations or removals.
#
# Run this file with: bash exercises.sh
#
# Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Hard
# =============================================================================


# =============================================================================
# EXERCISE 1: Count Your Packages ⭐
# =============================================================================
# Use dpkg to count how many packages are currently installed on your system.
# Print the result in the format: "Total installed packages: <number>"
#
# Hint: Use dpkg -l, filter for lines starting with "ii", and count them.
#
# Expected output (number will vary):
#   Total installed packages: 1847

echo "============================================================"
echo "EXERCISE 1: Count Your Packages"
echo "============================================================"

# YOUR CODE HERE


echo ""


# =============================================================================
# EXERCISE 2: Search for Packages ⭐
# =============================================================================
# Search the package cache for packages related to "python3".
# Display only the package names (not descriptions), limit to first 10 results.
#
# Hint: Use apt-cache search, then pipe through awk to get the first column.
#
# Expected output (will vary):
#   python3-minimal
#   python3-dev
#   ...

echo "============================================================"
echo "EXERCISE 2: Search for Packages"
echo "============================================================"

# YOUR CODE HERE


echo ""


# =============================================================================
# EXERCISE 3: Package Detective ⭐⭐
# =============================================================================
# For the package "coreutils" (which provides basic commands like ls, cp, mv):
# 1. Show the package version
# 2. Show the installed size
# 3. Count how many files it installed on your system
#
# Hint: Use apt-cache show for info, and dpkg -L to list files.
#
# Expected output (versions will vary):
#   Package: coreutils
#   Version: 8.32-4.1ubuntu1
#   Installed-Size: 7244 KB
#   Files installed: 157

echo "============================================================"
echo "EXERCISE 3: Package Detective"
echo "============================================================"

# YOUR CODE HERE


echo ""


# =============================================================================
# EXERCISE 4: Find the Owner ⭐⭐
# =============================================================================
# For each of the following files, find which package installed them:
#   /usr/bin/whoami
#   /usr/bin/sort
#   /usr/bin/less
#
# Print each result on its own line.
#
# Hint: Use dpkg -S <filepath>
#
# Expected output:
#   /usr/bin/whoami is owned by: coreutils
#   /usr/bin/sort is owned by: coreutils
#   /usr/bin/less is owned by: less

echo "============================================================"
echo "EXERCISE 4: Find the Owner"
echo "============================================================"

# YOUR CODE HERE


echo ""


# =============================================================================
# EXERCISE 5: Dependency Tree ⭐⭐
# =============================================================================
# Show the dependencies of the "curl" package.
# Then count how many dependencies it has (lines containing "Depends:").
#
# Hint: Use apt-cache depends curl
#
# Expected output (numbers will vary):
#   Dependencies for curl:
#     Depends: libc6
#     Depends: libcurl4
#     ...
#   Total dependencies: 5

echo "============================================================"
echo "EXERCISE 5: Dependency Tree"
echo "============================================================"

# YOUR CODE HERE


echo ""


# =============================================================================
# EXERCISE 6: Repository Inspector ⭐⭐
# =============================================================================
# Write commands to:
# 1. Count the number of active (non-commented) repository lines in /etc/apt/sources.list
# 2. List all additional source files in /etc/apt/sources.list.d/
# 3. Show the total number of packages available in your repositories
#
# Hint: Use grep -v "^#" to filter comments, apt-cache stats for totals
#
# Expected output (numbers will vary):
#   Active source lines: 4
#   Additional source files: 2
#   Total packages available: 68432

echo "============================================================"
echo "EXERCISE 6: Repository Inspector"
echo "============================================================"

# YOUR CODE HERE


echo ""


# =============================================================================
# EXERCISE 7: Package Size Report ⭐⭐⭐
# =============================================================================
# Create a report of the 5 largest installed packages.
# For each package, show:
#   - Package name
#   - Installed size in MB (convert from KB)
#
# Format the output as a nice table.
#
# Hint: Use dpkg-query with --showformat, sort numerically, convert KB to MB.
#
# Expected output (will vary):
#   ┌─────────────────────────────────────────────┐
#   │ Top 5 Largest Installed Packages            │
#   ├─────────────────────────────────────────────┤
#   │ linux-firmware              350.2 MB        │
#   │ linux-modules-5.15          150.8 MB        │
#   │ ...                                         │
#   └─────────────────────────────────────────────┘

echo "============================================================"
echo "EXERCISE 7: Package Size Report"
echo "============================================================"

# YOUR CODE HERE


echo ""


# =============================================================================
# EXERCISE 8: Upgradable Packages Summary ⭐⭐⭐
# =============================================================================
# Write a script that:
# 1. Checks how many packages can be upgraded
# 2. If there are upgradable packages, list the first 5 with their current
#    and new versions
# 3. If no packages can be upgraded, print "System is up to date! ✅"
#
# Hint: Use apt list --upgradable, parse the output
#
# Expected output (if upgrades available):
#   Upgradable packages: 12
#   Package              Current → Available
#   bash                 5.1-6   → 5.1-7
#   ...
#
# Expected output (if no upgrades):
#   System is up to date! ✅

echo "============================================================"
echo "EXERCISE 8: Upgradable Packages Summary"
echo "============================================================"

# YOUR CODE HERE


echo ""


# =============================================================================
# EXERCISE 9: Package Comparison Tool ⭐⭐⭐
# =============================================================================
# Write a script that takes a list of package names and for each one, shows:
#   - Whether it's installed or not (✅/❌)
#   - If installed, the version number
#   - If not installed, print "Not installed"
#
# Check these packages: vim, git, curl, nginx, htop, docker.io, nodejs
#
# Hint: Use dpkg -s <package> and check the exit code ($?)
#
# Expected output (will vary):
#   ✅ vim         — Installed (version: 2:8.2.3995-1ubuntu2)
#   ✅ git         — Installed (version: 1:2.34.1-1ubuntu1)
#   ❌ nginx       — Not installed
#   ...

echo "============================================================"
echo "EXERCISE 9: Package Comparison Tool"
echo "============================================================"

# YOUR CODE HERE


echo ""


# =============================================================================
# EXERCISE 10: Build a Package Manager Helper ⭐⭐⭐
# =============================================================================
# Create a mini package management reference tool that:
# 1. Shows total installed packages
# 2. Shows total available packages
# 3. Shows total upgradable packages
# 4. Shows disk space used by packages (sum of all installed sizes)
# 5. Shows the 3 most recently installed packages
#
# Hint: Use dpkg-query, apt-cache stats, apt list --upgradable
#       For recently installed, check /var/log/dpkg.log (if available)
#
# Expected output:
#   ╔══════════════════════════════════════════╗
#   ║     Package Management Dashboard         ║
#   ╠══════════════════════════════════════════╣
#   ║ Installed packages:  1847                ║
#   ║ Available packages:  68432               ║
#   ║ Upgradable packages: 12                  ║
#   ║ Total disk usage:    2.3 GB              ║
#   ║                                          ║
#   ║ Recently installed:                      ║
#   ║   • vim (2024-01-15)                     ║
#   ║   • git (2024-01-14)                     ║
#   ║   • curl (2024-01-14)                    ║
#   ╚══════════════════════════════════════════╝

echo "============================================================"
echo "EXERCISE 10: Package Management Dashboard"
echo "============================================================"

# YOUR CODE HERE


echo ""


echo "============================================================"
echo "Great work! Check solutions.sh to compare your answers."
echo "============================================================"
