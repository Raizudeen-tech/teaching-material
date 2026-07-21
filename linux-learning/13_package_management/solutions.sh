#!/bin/bash
# =============================================================================
# Phase 13: Package Management & Software — Solutions
# =============================================================================
# Complete solutions to all exercises. Try to solve them yourself first!
# =============================================================================


# =============================================================================
# SOLUTION 1: Count Your Packages
# =============================================================================
echo "============================================================"
echo "SOLUTION 1: Count Your Packages"
echo "============================================================"

# Method 1: Using dpkg -l and grep
TOTAL=$(dpkg -l 2>/dev/null | grep "^ii" | wc -l)
echo "Total installed packages: $TOTAL"

# Method 2: Using dpkg-query
echo ""
echo "Alternative method (dpkg-query):"
TOTAL2=$(dpkg-query -l 2>/dev/null | grep "^ii" | wc -l)
echo "Total installed packages: $TOTAL2"

echo ""


# =============================================================================
# SOLUTION 2: Search for Packages
# =============================================================================
echo "============================================================"
echo "SOLUTION 2: Search for Packages"
echo "============================================================"

# Method 1: apt-cache search with awk
echo "--- Python3 packages (first 10, names only) ---"
apt-cache search "python3" 2>/dev/null | awk '{print $1}' | head -10

# Method 2: Using apt list
echo ""
echo "Alternative (apt list):"
apt list 2>/dev/null | grep "python3" | head -5 | awk -F/ '{print $1}'

echo ""


# =============================================================================
# SOLUTION 3: Package Detective
# =============================================================================
echo "============================================================"
echo "SOLUTION 3: Package Detective"
echo "============================================================"

PKG="coreutils"

# Get package info
echo "Package: $PKG"
echo "Version: $(apt-cache show $PKG 2>/dev/null | grep "^Version:" | head -1 | awk '{print $2}')"
echo "Installed-Size: $(apt-cache show $PKG 2>/dev/null | grep "^Installed-Size:" | head -1 | awk '{print $2}') KB"

# Count files
FILE_COUNT=$(dpkg -L $PKG 2>/dev/null | wc -l)
echo "Files installed: $FILE_COUNT"

echo ""


# =============================================================================
# SOLUTION 4: Find the Owner
# =============================================================================
echo "============================================================"
echo "SOLUTION 4: Find the Owner"
echo "============================================================"

# Method 1: Simple approach
FILES="/usr/bin/whoami /usr/bin/sort /usr/bin/less"
for filepath in $FILES; do
    if [ -f "$filepath" ]; then
        OWNER=$(dpkg -S "$filepath" 2>/dev/null | awk -F: '{print $1}')
        echo "$filepath is owned by: $OWNER"
    else
        echo "$filepath does not exist on this system"
    fi
done

# Method 2: Using a function
echo ""
echo "Alternative (using a function):"
find_owner() {
    local file="$1"
    local pkg=$(dpkg -S "$file" 2>/dev/null | cut -d: -f1)
    printf "  %-20s → %s\n" "$file" "${pkg:-unknown}"
}
find_owner "/usr/bin/whoami"
find_owner "/usr/bin/sort"
find_owner "/usr/bin/less"

echo ""


# =============================================================================
# SOLUTION 5: Dependency Tree
# =============================================================================
echo "============================================================"
echo "SOLUTION 5: Dependency Tree"
echo "============================================================"

PKG="curl"
echo "Dependencies for $PKG:"
apt-cache depends "$PKG" 2>/dev/null | grep "Depends:" | while read line; do
    echo "  $line"
done

DEP_COUNT=$(apt-cache depends "$PKG" 2>/dev/null | grep "Depends:" | wc -l)
echo "Total dependencies: $DEP_COUNT"

echo ""


# =============================================================================
# SOLUTION 6: Repository Inspector
# =============================================================================
echo "============================================================"
echo "SOLUTION 6: Repository Inspector"
echo "============================================================"

# Count active source lines
if [ -f /etc/apt/sources.list ]; then
    ACTIVE_LINES=$(grep -v "^#" /etc/apt/sources.list 2>/dev/null | grep -v "^$" | wc -l)
    echo "Active source lines: $ACTIVE_LINES"
else
    echo "Active source lines: 0 (sources.list not found)"
fi

# List additional sources
if [ -d /etc/apt/sources.list.d/ ]; then
    EXTRA_FILES=$(ls /etc/apt/sources.list.d/ 2>/dev/null | wc -l)
    echo "Additional source files: $EXTRA_FILES"
    ls /etc/apt/sources.list.d/ 2>/dev/null | while read f; do
        echo "  📁 $f"
    done
else
    echo "Additional source files: 0"
fi

# Total available packages
TOTAL_AVAILABLE=$(apt-cache stats 2>/dev/null | grep "Total package names" | awk '{print $NF}')
echo "Total packages available: ${TOTAL_AVAILABLE:-N/A}"

echo ""


# =============================================================================
# SOLUTION 7: Package Size Report
# =============================================================================
echo "============================================================"
echo "SOLUTION 7: Package Size Report"
echo "============================================================"

echo "┌──────────────────────────────────────────────┐"
echo "│ Top 5 Largest Installed Packages             │"
echo "├──────────────────────────────────────────────┤"

dpkg-query -W --showformat='${Installed-Size}\t${Package}\n' 2>/dev/null | \
    sort -rn | head -5 | while read size pkg; do
    # Convert KB to MB
    size_mb=$(awk "BEGIN {printf \"%.1f\", $size / 1024}")
    printf "│  %-30s %8s MB  │\n" "$pkg" "$size_mb"
done

echo "└──────────────────────────────────────────────┘"

echo ""


# =============================================================================
# SOLUTION 8: Upgradable Packages Summary
# =============================================================================
echo "============================================================"
echo "SOLUTION 8: Upgradable Packages Summary"
echo "============================================================"

# Count upgradable packages
UPGRADABLE_COUNT=$(apt list --upgradable 2>/dev/null | tail -n +2 | wc -l)

if [ "$UPGRADABLE_COUNT" -eq 0 ]; then
    echo "System is up to date! ✅"
else
    echo "Upgradable packages: $UPGRADABLE_COUNT"
    echo ""
    printf "  %-25s %-15s → %s\n" "Package" "Current" "Available"
    echo "  $(printf '%.0s-' {1..55})"

    apt list --upgradable 2>/dev/null | tail -n +2 | head -5 | while read line; do
        # Parse package name and versions
        PKG_NAME=$(echo "$line" | awk -F/ '{print $1}')
        VERSIONS=$(echo "$line" | grep -oP '\d+[\w.:~+-]*' | head -2)
        CURRENT=$(echo "$VERSIONS" | head -1)
        AVAILABLE=$(echo "$VERSIONS" | tail -1)
        printf "  %-25s %-15s → %s\n" "$PKG_NAME" "$CURRENT" "$AVAILABLE"
    done
fi

echo ""


# =============================================================================
# SOLUTION 9: Package Comparison Tool
# =============================================================================
echo "============================================================"
echo "SOLUTION 9: Package Comparison Tool"
echo "============================================================"

PACKAGES="vim git curl nginx htop docker.io nodejs"

for pkg in $PACKAGES; do
    if dpkg -s "$pkg" &> /dev/null; then
        VERSION=$(dpkg -s "$pkg" 2>/dev/null | grep "^Version:" | awk '{print $2}')
        echo "  ✅ $(printf '%-15s' "$pkg") — Installed (version: $VERSION)"
    else
        echo "  ❌ $(printf '%-15s' "$pkg") — Not installed"
    fi
done

echo ""


# =============================================================================
# SOLUTION 10: Package Management Dashboard
# =============================================================================
echo "============================================================"
echo "SOLUTION 10: Package Management Dashboard"
echo "============================================================"

# Gather data
INSTALLED=$(dpkg -l 2>/dev/null | grep "^ii" | wc -l)
AVAILABLE=$(apt-cache stats 2>/dev/null | grep "Total package names" | awk '{print $NF}')
UPGRADABLE=$(apt list --upgradable 2>/dev/null | tail -n +2 | wc -l)

# Calculate total disk usage in MB then convert to GB
TOTAL_SIZE_KB=$(dpkg-query -W --showformat='${Installed-Size}\n' 2>/dev/null | \
    awk '{sum += $1} END {print sum}')
TOTAL_SIZE_GB=$(awk "BEGIN {printf \"%.1f\", ${TOTAL_SIZE_KB:-0} / 1048576}")

echo "╔══════════════════════════════════════════════╗"
echo "║     Package Management Dashboard             ║"
echo "╠══════════════════════════════════════════════╣"
printf "║ Installed packages:  %-24s ║\n" "$INSTALLED"
printf "║ Available packages:  %-24s ║\n" "${AVAILABLE:-N/A}"
printf "║ Upgradable packages: %-24s ║\n" "$UPGRADABLE"
printf "║ Total disk usage:    %-24s ║\n" "${TOTAL_SIZE_GB} GB"
echo "║                                              ║"

# Recently installed packages (from dpkg log if available)
echo "║ Recently installed:                          ║"
if [ -f /var/log/dpkg.log ]; then
    grep " install " /var/log/dpkg.log 2>/dev/null | tail -3 | while read line; do
        DATE=$(echo "$line" | awk '{print $1}')
        PKG=$(echo "$line" | awk '{print $4}' | cut -d: -f1)
        printf "║   • %-20s (%s)            ║\n" "$PKG" "$DATE"
    done
else
    echo "║   (dpkg log not available)                   ║"
fi

echo "╚══════════════════════════════════════════════╝"

echo ""


echo "============================================================"
echo "All solutions complete! Compare with your answers."
echo "============================================================"
