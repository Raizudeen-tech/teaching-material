#!/bin/bash
# =============================================================================
# Phase 2: Navigating the File System — Examples
# =============================================================================
# This file demonstrates how to navigate the Linux filesystem:
#   - Checking your current location (pwd)
#   - Listing files and directories (ls with various flags)
#   - Changing directories (cd)
#   - Absolute vs relative paths
#   - Using tree for visual overview
#
# Run this file:  bash examples.sh
# =============================================================================


# Create a temporary workspace for safe demonstrations
DEMO_DIR=$(mktemp -d /tmp/linux_nav_demo_XXXXXX)
echo "Created temporary demo directory: $DEMO_DIR"
echo ""

# Set up a sample directory structure for demos
mkdir -p "$DEMO_DIR/Documents/projects/website"
mkdir -p "$DEMO_DIR/Documents/projects/app"
mkdir -p "$DEMO_DIR/Documents/notes"
mkdir -p "$DEMO_DIR/Downloads"
mkdir -p "$DEMO_DIR/Pictures/vacation"
mkdir -p "$DEMO_DIR/Music"
mkdir -p "$DEMO_DIR/.config/settings"

# Create some sample files
echo "Hello World" > "$DEMO_DIR/Documents/notes/readme.txt"
echo "print('hello')" > "$DEMO_DIR/Documents/projects/app/main.py"
echo "<html>Hello</html>" > "$DEMO_DIR/Documents/projects/website/index.html"
echo "body { color: red }" > "$DEMO_DIR/Documents/projects/website/style.css"
echo "Personal diary" > "$DEMO_DIR/Documents/diary.txt"
echo "Important tasks" > "$DEMO_DIR/Documents/todo.txt"
echo "Photo metadata" > "$DEMO_DIR/Pictures/vacation/photo1.jpg"
echo "Photo metadata" > "$DEMO_DIR/Pictures/vacation/photo2.jpg"
echo "Download content" > "$DEMO_DIR/Downloads/setup.deb"
echo "Archive content" > "$DEMO_DIR/Downloads/backup.tar.gz"
echo "hidden config" > "$DEMO_DIR/.config/settings/app.conf"
echo "bashrc content" > "$DEMO_DIR/.bashrc"
echo "profile content" > "$DEMO_DIR/.profile"


# -----------------------------------------------------------------------------
# Example 1: pwd — Where Am I Right Now?
# -----------------------------------------------------------------------------
echo "========================================"
echo "Example 1: pwd — Where Am I?"
echo "========================================"
echo "Your current location is:"
pwd
echo ""
echo "Let's move to the demo directory and check again:"
cd "$DEMO_DIR"
echo "Now we are at:"
pwd
echo ""


# -----------------------------------------------------------------------------
# Example 2: ls — Basic File Listing
# -----------------------------------------------------------------------------
echo "========================================"
echo "Example 2: ls — Basic Listing"
echo "========================================"
cd "$DEMO_DIR"
echo "Contents of our demo home directory:"
ls
echo ""
echo "Notice: Hidden files (starting with .) are NOT shown by default!"
echo ""


# -----------------------------------------------------------------------------
# Example 3: ls -a — Show ALL Files (Including Hidden)
# -----------------------------------------------------------------------------
echo "========================================"
echo "Example 3: ls -a — Show Hidden Files"
echo "========================================"
cd "$DEMO_DIR"
echo "All files, including hidden ones:"
ls -a
echo ""
echo "See the files starting with '.' ? Those are hidden files!"
echo ".bashrc and .profile are hidden configuration files."
echo ""


# -----------------------------------------------------------------------------
# Example 4: ls -l — Long Format (Detailed View)
# -----------------------------------------------------------------------------
echo "========================================"
echo "Example 4: ls -l — Long Format"
echo "========================================"
cd "$DEMO_DIR"
echo "Detailed listing:"
ls -l
echo ""
echo "Reading the output:"
echo "  d = directory, - = regular file"
echo "  rwxr-xr-x = permissions (read, write, execute)"
echo "  The number = hard link count"
echo "  Then: owner, group, size, date, name"
echo ""


# -----------------------------------------------------------------------------
# Example 5: ls -lh — Human-Readable File Sizes
# -----------------------------------------------------------------------------
echo "========================================"
echo "Example 5: ls -lh — Human-Readable Sizes"
echo "========================================"
cd "$DEMO_DIR/Documents"
echo "Listing with human-readable sizes:"
ls -lh
echo ""
echo "Instead of bytes, you see K (kilobytes), M (megabytes), etc."
echo ""


# -----------------------------------------------------------------------------
# Example 6: ls -R — Recursive Listing
# -----------------------------------------------------------------------------
echo "========================================"
echo "Example 6: ls -R — Recursive Listing"
echo "========================================"
cd "$DEMO_DIR"
echo "Everything inside Documents (recursively):"
ls -R Documents
echo ""
echo "Recursive listing shows ALL subdirectories and their contents."
echo ""


# -----------------------------------------------------------------------------
# Example 7: ls -lt — Sort by Modification Time
# -----------------------------------------------------------------------------
echo "========================================"
echo "Example 7: ls -lt — Sort by Time"
echo "========================================"
cd "$DEMO_DIR/Documents"

# Touch files at different times to show sorting
sleep 1
touch todo.txt
sleep 1
touch diary.txt

echo "Files sorted by modification time (newest first):"
ls -lt
echo ""
echo "The most recently modified file appears at the top!"
echo ""


# -----------------------------------------------------------------------------
# Example 8: cd — Changing Directories
# -----------------------------------------------------------------------------
echo "========================================"
echo "Example 8: cd — Moving Around"
echo "========================================"
cd "$DEMO_DIR"
echo "Starting at: $(pwd)"
echo ""

cd Documents
echo "After 'cd Documents': $(pwd)"

cd projects/website
echo "After 'cd projects/website': $(pwd)"

cd ..
echo "After 'cd ..': $(pwd)"

cd ../..
echo "After 'cd ../..': $(pwd)"

cd ~
echo "After 'cd ~': $(pwd)"
echo "(~ always takes you to your home directory)"
echo ""


# -----------------------------------------------------------------------------
# Example 9: Absolute vs Relative Paths
# -----------------------------------------------------------------------------
echo "========================================"
echo "Example 9: Absolute vs Relative Paths"
echo "========================================"
echo ""
echo "ABSOLUTE paths start from / (root) — they work from anywhere:"
echo "  cd $DEMO_DIR/Documents/projects"
cd "$DEMO_DIR/Documents/projects"
echo "  Now at: $(pwd)"
echo ""

echo "RELATIVE paths start from where you are now:"
cd "$DEMO_DIR"
echo "  Currently at: $(pwd)"
echo "  cd Documents/projects   (relative — from current location)"
cd Documents/projects
echo "  Now at: $(pwd)"
echo ""

echo "Key difference:"
echo "  /home/rahul/Documents  ← Absolute (starts with /)"
echo "  Documents              ← Relative (starts with a name)"
echo ""


# -----------------------------------------------------------------------------
# Example 10: Special Shortcuts — . , .. , ~ , -
# -----------------------------------------------------------------------------
echo "========================================"
echo "Example 10: Special Directory Shortcuts"
echo "========================================"
cd "$DEMO_DIR"
echo ""

echo ". (dot) = current directory"
echo "  Current: $(pwd)"
ls .
echo ""

echo ".. (dot-dot) = parent directory"
cd Documents
echo "  Currently in: $(pwd)"
echo "  Contents of parent (..):"
ls ..
echo ""

echo "~ (tilde) = home directory"
echo "  Home is: $HOME"
echo ""

echo "- (dash) = previous directory"
cd "$DEMO_DIR/Documents"
echo "  Currently in: $(pwd)"
cd "$DEMO_DIR/Pictures"
echo "  Moved to: $(pwd)"
cd - > /dev/null
echo "  After 'cd -': $(pwd) (jumped back!)"
echo ""


# -----------------------------------------------------------------------------
# Example 11: Combining ls Flags
# -----------------------------------------------------------------------------
echo "========================================"
echo "Example 11: Combining ls Flags"
echo "========================================"
cd "$DEMO_DIR"
echo ""

echo "ls -la (long format + show hidden files):"
ls -la
echo ""

echo "ls -lah (long + hidden + human-readable sizes):"
ls -lah
echo ""

echo "ls -lSr (long + sort by size + reverse — smallest first):"
ls -lSr Documents/
echo ""


# -----------------------------------------------------------------------------
# Example 12: tree — Visual Directory Structure
# -----------------------------------------------------------------------------
echo "========================================"
echo "Example 12: tree — Visual Overview"
echo "========================================"
cd "$DEMO_DIR"

if command -v tree &> /dev/null; then
    echo "Full tree of our demo directory:"
    tree
    echo ""
    echo "Tree limited to 2 levels deep:"
    tree -L 2
    echo ""
    echo "Directories only (no files):"
    tree -d
else
    echo "tree is not installed. Install it with:"
    echo "  sudo apt install tree      # Ubuntu/Debian"
    echo "  sudo dnf install tree      # Fedora"
    echo ""
    echo "Here's a workaround using find and sed:"
    find . -maxdepth 3 | head -20 | sed 's|[^/]*/|  |g'
fi
echo ""


# Clean up the demo directory
rm -rf "$DEMO_DIR"
echo "========================================"
echo "Demo directory cleaned up. All done!"
echo "========================================"


# =============================================================================
# 🎉 Excellent! You now know how to navigate the Linux filesystem!
# Practice by exploring YOUR system — try ls /etc, ls /var/log, etc.
# Remember: you can't break anything just by looking!
# =============================================================================
