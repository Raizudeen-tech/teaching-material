#!/bin/bash
# =============================================================================
# Phase 2: Navigating the File System — Solutions
# =============================================================================
# These are sample solutions. Your answers may differ and still be correct!
# There are often multiple ways to navigate and list files in Linux.
# =============================================================================


# Set up the same workspace as exercises
WORK_DIR=$(mktemp -d /tmp/linux_nav_solutions_XXXXXX)
mkdir -p "$WORK_DIR/home/priya/Documents/college/semester1"
mkdir -p "$WORK_DIR/home/priya/Documents/college/semester2"
mkdir -p "$WORK_DIR/home/priya/Documents/personal"
mkdir -p "$WORK_DIR/home/priya/Downloads"
mkdir -p "$WORK_DIR/home/priya/Pictures/wedding"
mkdir -p "$WORK_DIR/home/priya/Pictures/trip_goa"
mkdir -p "$WORK_DIR/home/priya/Music/bollywood"
mkdir -p "$WORK_DIR/home/priya/.config"
echo "Assignment 1" > "$WORK_DIR/home/priya/Documents/college/semester1/math.txt"
echo "Assignment 2" > "$WORK_DIR/home/priya/Documents/college/semester1/physics.txt"
echo "Lab report" > "$WORK_DIR/home/priya/Documents/college/semester2/chemistry.txt"
echo "My diary" > "$WORK_DIR/home/priya/Documents/personal/diary.txt"
echo "Shopping list" > "$WORK_DIR/home/priya/Documents/personal/shopping.txt"
echo "Vacation" > "$WORK_DIR/home/priya/Pictures/trip_goa/beach.jpg"
echo "Party" > "$WORK_DIR/home/priya/Pictures/wedding/ceremony.jpg"
echo "Song data" > "$WORK_DIR/home/priya/Music/bollywood/song1.mp3"
echo "App config" > "$WORK_DIR/home/priya/.config/settings.conf"
echo "hidden file" > "$WORK_DIR/home/priya/.bashrc"

echo "Solutions workspace created at: $WORK_DIR"
echo ""


# -----------------------------------------------------------------------------
# Exercise 1: Where Am I?
# -----------------------------------------------------------------------------
echo "--- Exercise 1 ---"
pwd
echo ""


# -----------------------------------------------------------------------------
# Exercise 2: What's in Priya's Home?
# -----------------------------------------------------------------------------
echo "--- Exercise 2 ---"
ls "$WORK_DIR/home/priya"
echo ""

# Alternative: cd first, then ls
# cd "$WORK_DIR/home/priya"
# ls


# -----------------------------------------------------------------------------
# Exercise 3: Show Hidden Files
# -----------------------------------------------------------------------------
echo "--- Exercise 3 ---"
ls -a "$WORK_DIR/home/priya"
echo ""

# Alternative: Long format with hidden files
# ls -la "$WORK_DIR/home/priya"


# -----------------------------------------------------------------------------
# Exercise 4: Detailed Listing
# -----------------------------------------------------------------------------
echo "--- Exercise 4 ---"
ls -lh "$WORK_DIR/home/priya/Documents"
echo ""

# Alternative: All details including hidden
# ls -lah "$WORK_DIR/home/priya/Documents"


# -----------------------------------------------------------------------------
# Exercise 5: Navigate with cd
# -----------------------------------------------------------------------------
echo "--- Exercise 5 ---"
cd "$WORK_DIR/home/priya"
cd Documents/college/semester1
pwd
echo ""

# Alternative: Do it all with an absolute path
# cd "$WORK_DIR/home/priya/Documents/college/semester1"
# pwd


# -----------------------------------------------------------------------------
# Exercise 6: Go Up and Around
# -----------------------------------------------------------------------------
echo "--- Exercise 6 ---"
cd "$WORK_DIR/home/priya/Documents/college/semester1"
cd ../../../Pictures/trip_goa
ls
pwd
echo ""

# Alternative: Using more explicit steps
# cd "$WORK_DIR/home/priya/Documents/college/semester1"
# cd ..          # Now in college
# cd ..          # Now in Documents
# cd ..          # Now in priya
# cd Pictures/trip_goa
# ls
# pwd


# -----------------------------------------------------------------------------
# Exercise 7: Recursive Listing
# -----------------------------------------------------------------------------
echo "--- Exercise 7 ---"
ls -R "$WORK_DIR/home/priya/Documents"
echo ""

# Alternative: Using tree if available
# tree "$WORK_DIR/home/priya/Documents"

# Alternative: Using find
# find "$WORK_DIR/home/priya/Documents" -type f


# -----------------------------------------------------------------------------
# Exercise 8: Sort by Time
# -----------------------------------------------------------------------------
echo "--- Exercise 8 ---"
touch "$WORK_DIR/home/priya/Documents/personal/diary.txt"
ls -lt "$WORK_DIR/home/priya/Documents/personal"
echo ""

# Alternative: Reverse time sort (oldest first)
# ls -ltr "$WORK_DIR/home/priya/Documents/personal"


# -----------------------------------------------------------------------------
# Exercise 9: Tree View
# -----------------------------------------------------------------------------
echo "--- Exercise 9 ---"
if command -v tree &> /dev/null; then
    tree -L 2 "$WORK_DIR/home/priya"
else
    echo "(tree not installed, using ls -R as fallback)"
    ls -R "$WORK_DIR/home/priya"
fi
echo ""

# Alternative: Using find to mimic tree
# find "$WORK_DIR/home/priya" -maxdepth 2 | sort


# -----------------------------------------------------------------------------
# Exercise 10: Full Navigation Challenge
# -----------------------------------------------------------------------------
echo "--- Exercise 10 ---"

# Step 1: Start at home
cd "$WORK_DIR/home/priya"
echo "Step 1: $(pwd)"

# Step 2: Navigate to semester2 (relative)
cd Documents/college/semester2
echo "Step 2: $(pwd)"

# Step 3: Go back to home
cd "$WORK_DIR/home/priya"
echo "Step 3: $(pwd)"

# Step 4: Navigate to Music/bollywood (relative)
cd Music/bollywood
echo "Step 4: $(pwd)"

# Step 5: Go up two directories
cd ../..
echo "Step 5: $(pwd)"

# Step 6: Navigate to Pictures/wedding (absolute)
cd "$WORK_DIR/home/priya/Pictures/wedding"
echo "Step 6: $(pwd)"

# Step 7: List files
echo "Files in wedding:"
ls
echo ""

# Alternative for Step 3: In a real system, you'd use cd ~ or just cd
# cd ~
# echo "Step 3: $(pwd)"


# Clean up
rm -rf "$WORK_DIR"
echo "========================================"
echo "Solutions workspace cleaned up!"
echo "========================================"


# =============================================================================
# 🎉 Great job! Compare your solutions with these.
# Remember: if your output matches, your solution is correct
# even if it's different from what's shown here!
# =============================================================================
