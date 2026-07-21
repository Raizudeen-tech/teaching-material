#!/bin/bash
# =============================================================================
# Phase 13: Package Management & Software — Examples
# =============================================================================
# These examples demonstrate package management commands on Debian/Ubuntu.
# NOTE: To avoid making actual system changes, many commands are displayed
# using 'echo' or run in read-only/query mode. Commands that would require
# sudo are shown but not executed.
# =============================================================================


# =============================================================================
# EXAMPLE 1: Checking Your Package Manager
# =============================================================================
echo "============================================================"
echo "EXAMPLE 1: Checking Your Package Manager"
echo "============================================================"

# Check which package manager is available
echo "--- Checking if APT is available ---"
if command -v apt &> /dev/null; then
    echo "✅ APT is available: $(which apt)"
    echo "   APT version: $(apt --version 2>/dev/null | head -1)"
else
    echo "❌ APT is not available on this system"
fi

echo ""

# Check if dpkg is available
if command -v dpkg &> /dev/null; then
    echo "✅ dpkg is available: $(which dpkg)"
    echo "   dpkg version: $(dpkg --version | head -1)"
else
    echo "❌ dpkg is not available on this system"
fi

echo ""

# Check if snap is available
if command -v snap &> /dev/null; then
    echo "✅ Snap is available: $(which snap)"
else
    echo "ℹ️  Snap is not installed on this system"
fi

echo ""


# =============================================================================
# EXAMPLE 2: Listing Installed Packages
# =============================================================================
echo "============================================================"
echo "EXAMPLE 2: Listing Installed Packages"
echo "============================================================"

# Count total installed packages
echo "--- Total installed packages ---"
TOTAL_PACKAGES=$(dpkg -l 2>/dev/null | grep "^ii" | wc -l)
echo "You have $TOTAL_PACKAGES packages installed on this system."

echo ""

# Show the first 10 installed packages (name and version)
echo "--- First 10 installed packages ---"
dpkg -l 2>/dev/null | grep "^ii" | awk '{printf "  %-30s %s\n", $2, $3}' | head -10

echo ""

# List installed packages matching a pattern
echo "--- Installed packages containing 'lib' (first 5) ---"
dpkg -l 2>/dev/null | grep "^ii" | awk '{print $2}' | grep "lib" | head -5 | while read pkg; do
    echo "  📦 $pkg"
done

echo ""


# =============================================================================
# EXAMPLE 3: Searching for Packages
# =============================================================================
echo "============================================================"
echo "EXAMPLE 3: Searching for Packages"
echo "============================================================"

# Search for packages related to a topic
echo "--- Searching for 'text editor' packages (first 5 results) ---"
apt-cache search "text editor" 2>/dev/null | head -5 | while read line; do
    echo "  🔍 $line"
done

echo ""

# Search with more specific terms
echo "--- Searching for packages starting with 'vim' ---"
apt-cache search "^vim" 2>/dev/null | head -5 | while read line; do
    echo "  🔍 $line"
done

echo ""


# =============================================================================
# EXAMPLE 4: Getting Package Information
# =============================================================================
echo "============================================================"
echo "EXAMPLE 4: Getting Package Information"
echo "============================================================"

# Show details about a common package (bash, which is always installed)
PACKAGE="bash"
echo "--- Detailed info for '$PACKAGE' ---"
if apt-cache show "$PACKAGE" &> /dev/null; then
    echo "  Package:     $(apt-cache show $PACKAGE 2>/dev/null | grep "^Package:" | head -1 | awk '{print $2}')"
    echo "  Version:     $(apt-cache show $PACKAGE 2>/dev/null | grep "^Version:" | head -1 | awk '{print $2}')"
    echo "  Size:        $(apt-cache show $PACKAGE 2>/dev/null | grep "^Installed-Size:" | head -1 | awk '{print $2}') KB"
    echo "  Section:     $(apt-cache show $PACKAGE 2>/dev/null | grep "^Section:" | head -1 | awk '{print $2}')"
    echo "  Description: $(apt-cache show $PACKAGE 2>/dev/null | grep "^Description:" | head -1 | cut -d: -f2-)"
fi

echo ""

# Show dependencies
echo "--- Dependencies for '$PACKAGE' ---"
apt-cache depends "$PACKAGE" 2>/dev/null | head -10 | while read line; do
    echo "  $line"
done

echo ""


# =============================================================================
# EXAMPLE 5: Understanding dpkg — Working with Installed Packages
# =============================================================================
echo "============================================================"
echo "EXAMPLE 5: Understanding dpkg"
echo "============================================================"

# List files installed by a package
echo "--- Files installed by 'bash' (first 10) ---"
dpkg -L bash 2>/dev/null | head -10 | while read file; do
    echo "  📄 $file"
done

echo ""

# Find which package owns a specific file
echo "--- Which package owns /bin/bash? ---"
OWNER=$(dpkg -S /bin/bash 2>/dev/null)
echo "  $OWNER"

echo ""

# Check package status
echo "--- Status of 'bash' package ---"
dpkg -s bash 2>/dev/null | grep -E "^(Package|Status|Version|Description):" | while read line; do
    echo "  $line"
done

echo ""


# =============================================================================
# EXAMPLE 6: Package Cache Statistics
# =============================================================================
echo "============================================================"
echo "EXAMPLE 6: Package Cache Statistics"
echo "============================================================"

echo "--- APT Cache Statistics ---"
apt-cache stats 2>/dev/null | while read line; do
    echo "  📊 $line"
done

echo ""


# =============================================================================
# EXAMPLE 7: Simulating Package Operations (Safe — No Actual Changes)
# =============================================================================
echo "============================================================"
echo "EXAMPLE 7: Simulating Package Operations"
echo "============================================================"

echo "These commands show what WOULD happen without making changes:"
echo ""

# Simulate an install (dry run)
echo "--- Simulating: apt install htop (dry run) ---"
echo "  Command: sudo apt install --dry-run htop"
echo "  (This shows what would be installed without actually installing)"
apt install --dry-run htop 2>/dev/null | grep -E "(Inst|Conf|will be)" | head -5 | while read line; do
    echo "    $line"
done

echo ""

# Show what autoremove would clean up
echo "--- Checking for packages that can be autoremoved ---"
echo "  Command: apt --dry-run autoremove"
AUTOREMOVE_COUNT=$(apt --dry-run autoremove 2>/dev/null | grep "^Remv" | wc -l)
echo "  Packages that could be autoremoved: $AUTOREMOVE_COUNT"

echo ""


# =============================================================================
# EXAMPLE 8: Understanding Repositories
# =============================================================================
echo "============================================================"
echo "EXAMPLE 8: Understanding Repositories"
echo "============================================================"

echo "--- Your configured APT sources ---"
if [ -f /etc/apt/sources.list ]; then
    echo "  Main sources file: /etc/apt/sources.list"
    # Count active (non-comment) lines
    ACTIVE_SOURCES=$(grep -v "^#" /etc/apt/sources.list 2>/dev/null | grep -v "^$" | wc -l)
    echo "  Active source lines: $ACTIVE_SOURCES"
    echo ""
    echo "  First 5 active sources:"
    grep -v "^#" /etc/apt/sources.list 2>/dev/null | grep -v "^$" | head -5 | while read line; do
        echo "    🌐 $line"
    done
fi

echo ""

# Check for additional sources
echo "--- Additional sources in /etc/apt/sources.list.d/ ---"
if [ -d /etc/apt/sources.list.d/ ]; then
    SOURCE_COUNT=$(ls /etc/apt/sources.list.d/ 2>/dev/null | wc -l)
    echo "  Additional source files: $SOURCE_COUNT"
    ls /etc/apt/sources.list.d/ 2>/dev/null | head -5 | while read file; do
        echo "    📁 $file"
    done
else
    echo "  No additional sources directory found."
fi

echo ""


# =============================================================================
# EXAMPLE 9: Listing Snap Packages
# =============================================================================
echo "============================================================"
echo "EXAMPLE 9: Snap Packages"
echo "============================================================"

if command -v snap &> /dev/null; then
    echo "--- Installed Snap packages ---"
    snap list 2>/dev/null | head -10 | while read line; do
        echo "  $line"
    done
    echo ""

    SNAP_COUNT=$(snap list 2>/dev/null | tail -n +2 | wc -l)
    echo "  Total installed snaps: $SNAP_COUNT"
else
    echo "  ℹ️  Snap is not installed on this system."
    echo "  To install: sudo apt install snapd"
    echo ""
    echo "  Common snap commands (for reference):"
    echo "    snap find <keyword>      — Search for snaps"
    echo "    sudo snap install <name> — Install a snap"
    echo "    snap list                — List installed snaps"
    echo "    sudo snap remove <name>  — Remove a snap"
    echo "    sudo snap refresh        — Update all snaps"
fi

echo ""


# =============================================================================
# EXAMPLE 10: Checking Upgradable Packages
# =============================================================================
echo "============================================================"
echo "EXAMPLE 10: Checking Upgradable Packages"
echo "============================================================"

echo "--- Packages that can be upgraded ---"
UPGRADABLE=$(apt list --upgradable 2>/dev/null | tail -n +2 | wc -l)
echo "  Total upgradable packages: $UPGRADABLE"

if [ "$UPGRADABLE" -gt 0 ]; then
    echo ""
    echo "  First 5 upgradable packages:"
    apt list --upgradable 2>/dev/null | tail -n +2 | head -5 | while read line; do
        echo "    ⬆️  $line"
    done
fi

echo ""


# =============================================================================
# EXAMPLE 11: Package Management Quick Reference
# =============================================================================
echo "============================================================"
echo "EXAMPLE 11: Package Management Quick Reference"
echo "============================================================"

echo ""
echo "  ┌──────────────────────────────────────────────────────────┐"
echo "  │           APT Quick Reference Card                       │"
echo "  ├──────────────────────────────────────────────────────────┤"
echo "  │ sudo apt update          → Refresh package lists         │"
echo "  │ sudo apt upgrade         → Upgrade installed packages    │"
echo "  │ sudo apt install <pkg>   → Install a package             │"
echo "  │ sudo apt remove <pkg>    → Remove a package              │"
echo "  │ sudo apt purge <pkg>     → Remove + delete config        │"
echo "  │ sudo apt autoremove      → Remove unused dependencies    │"
echo "  │ apt search <term>        → Search for packages           │"
echo "  │ apt show <pkg>           → Show package details          │"
echo "  │ apt list --installed     → List installed packages       │"
echo "  │ apt list --upgradable    → List upgradable packages      │"
echo "  ├──────────────────────────────────────────────────────────┤"
echo "  │           dpkg Quick Reference                           │"
echo "  ├──────────────────────────────────────────────────────────┤"
echo "  │ sudo dpkg -i file.deb    → Install a .deb file          │"
echo "  │ sudo dpkg -r <pkg>       → Remove a package             │"
echo "  │ dpkg -l                  → List all packages             │"
echo "  │ dpkg -L <pkg>            → List files in a package       │"
echo "  │ dpkg -S <file>           → Find package owning a file    │"
echo "  │ dpkg --info file.deb     → Show .deb file info           │"
echo "  └──────────────────────────────────────────────────────────┘"
echo ""


# =============================================================================
# EXAMPLE 12: Comparing Package Sizes
# =============================================================================
echo "============================================================"
echo "EXAMPLE 12: Comparing Package Sizes"
echo "============================================================"

echo "--- Top 10 largest installed packages ---"
dpkg-query -W --showformat='${Installed-Size}\t${Package}\n' 2>/dev/null | sort -rn | head -10 | while read size pkg; do
    # Convert KB to MB for readability
    size_mb=$(echo "scale=1; $size / 1024" | bc 2>/dev/null || echo "$size KB")
    printf "  📦 %-35s %s MB\n" "$pkg" "$size_mb"
done

echo ""


echo "============================================================"
echo "End of Package Management Examples!"
echo "Now try the exercises to test your knowledge."
echo "============================================================"
