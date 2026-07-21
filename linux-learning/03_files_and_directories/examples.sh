#!/bin/bash
# =============================================================================
# Phase 3: Working with Files & Directories — Examples
# =============================================================================
# This file demonstrates:
#   - Creating files and directories
#   - Copying, moving, and renaming
#   - Using wildcards
#   - Creating links
# =============================================================================

# We will create a safe temporary directory to play in so we don't mess up your system!
PLAYGROUND="phase3_playground"
mkdir -p "$PLAYGROUND"
cd "$PLAYGROUND" || exit

# -----------------------------------------------------------------------------
# Example 1: Creating Files (touch)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 1: Creating Files"
echo "========================================"
echo "Running: touch file1.txt file2.txt file3.txt"
touch file1.txt file2.txt file3.txt
echo "Let's see what was created:"
ls -l
echo ""

# -----------------------------------------------------------------------------
# Example 2: Creating Directories (mkdir)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 2: Creating Directories"
echo "========================================"
echo "Running: mkdir photos documents"
mkdir photos documents
echo "Running: mkdir -p work/project/code"
mkdir -p work/project/code
echo "Directory structure:"
ls -R
echo ""

# -----------------------------------------------------------------------------
# Example 3: Copying Files (cp)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 3: Copying Files"
echo "========================================"
echo "Running: cp file1.txt file1_backup.txt"
cp file1.txt file1_backup.txt
echo "Running: cp file2.txt documents/"
cp file2.txt documents/
echo "Contents of documents/:"
ls -l documents/
echo ""

# -----------------------------------------------------------------------------
# Example 4: Copying Directories (cp -r)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 4: Copying Directories"
echo "========================================"
echo "Running: cp -r documents documents_backup"
cp -r documents documents_backup
echo "Listing directories:"
ls -d doc*
echo ""

# -----------------------------------------------------------------------------
# Example 5: Moving and Renaming (mv)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 5: Moving and Renaming"
echo "========================================"
echo "Renaming: mv file3.txt secret_file.txt"
mv file3.txt secret_file.txt
echo "Moving: mv secret_file.txt documents/"
mv secret_file.txt documents/
echo "Listing documents/:"
ls -l documents/
echo ""

# -----------------------------------------------------------------------------
# Example 6: Using Wildcards (*)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 6: Wildcards"
echo "========================================"
echo "Creating some image files..."
touch img1.jpg img2.jpg img3.png
echo "Listing only .jpg files (ls *.jpg):"
ls *.jpg
echo ""

# -----------------------------------------------------------------------------
# Example 7: Creating Shortcuts (ln -s)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 7: Symbolic Links"
echo "========================================"
echo "Creating a shortcut to documents/secret_file.txt"
ln -s documents/secret_file.txt shortcut_to_secret.txt
echo "Listing to see the link (notice the -> symbol):"
ls -l shortcut_to_secret.txt
echo ""

# -----------------------------------------------------------------------------
# Example 8: Checking File Types (file)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 8: File Types"
echo "========================================"
echo "Let's check the type of our files:"
file file1.txt
file documents
file shortcut_to_secret.txt
echo ""

# -----------------------------------------------------------------------------
# Example 9: Deleting Files (rm)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 9: Deleting Files"
echo "========================================"
echo "Deleting file1_backup.txt..."
rm file1_backup.txt
echo "Deleting all .jpg files with wildcards (rm *.jpg)..."
rm *.jpg
ls -l
echo ""

# -----------------------------------------------------------------------------
# Example 10: Deleting Directories (rm -r)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 10: Deleting Directories"
echo "========================================"
echo "Deleting documents_backup directory..."
rm -r documents_backup
ls -d doc*
echo ""

# Cleanup playground
cd ..
rm -rf "$PLAYGROUND"

# =============================================================================
# 🎉 Congratulations! You've seen how to manipulate files!
# Try modifying these examples and running them to see what happens.
# =============================================================================
