#!/bin/bash
# =============================================================================
# Phase 11: Disk, Storage & Archives — Examples
# =============================================================================
# This file demonstrates:
#   - Checking disk space (df, du)
#   - Creating and extracting archives (tar)
#   - Compressing files (gzip)
# =============================================================================

PLAYGROUND="phase11_playground"
mkdir -p "$PLAYGROUND/important_data"
cd "$PLAYGROUND" || exit

# Create some dummy data
echo "This is a very important file." > important_data/file1.txt
echo "This is another important file." > important_data/file2.txt
# Create a slightly larger file
cat /etc/services | head -n 500 > important_data/large_file.txt 2>/dev/null || echo "Fake data" > important_data/large_file.txt

# -----------------------------------------------------------------------------
# Example 1: Checking Disk Space (df)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 1: Disk Free (df)"
echo "========================================"
echo "Checking disk space (human readable):"
df -h
echo ""

# -----------------------------------------------------------------------------
# Example 2: Checking Disk Usage (du)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 2: Disk Usage (du)"
echo "========================================"
echo "Checking how much space our 'important_data' folder uses:"
du -sh important_data/
echo ""
echo "Showing the size of every file inside it too:"
du -h important_data/
echo ""

# -----------------------------------------------------------------------------
# Example 3: Creating a Tar Archive
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 3: Creating an Archive (tar -c)"
echo "========================================"
echo "Bundling 'important_data' into 'backup.tar'..."
tar -cvf backup.tar important_data/
echo ""
echo "Let's see the new file:"
ls -lh backup.tar
echo ""

# -----------------------------------------------------------------------------
# Example 4: Viewing an Archive
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 4: Viewing an Archive (tar -t)"
echo "========================================"
echo "What's inside backup.tar?"
tar -tvf backup.tar
echo ""

# -----------------------------------------------------------------------------
# Example 5: Compressing with Gzip
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 5: Compressing (gzip)"
echo "========================================"
echo "Compressing the tar file (this will replace it with backup.tar.gz)..."
gzip backup.tar
echo "Comparing sizes (notice the .gz file is smaller):"
ls -lh backup.tar.gz
echo ""

# -----------------------------------------------------------------------------
# Example 6: The All-in-One Tar+Gzip
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 6: Tar + Gzip (-z flag)"
echo "========================================"
echo "Creating a compressed archive in one step:"
tar -czvf one_step_backup.tar.gz important_data/
echo ""

# -----------------------------------------------------------------------------
# Example 7: Extracting Archives
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 7: Extracting (tar -x)"
echo "========================================"
echo "Creating an extraction folder..."
mkdir restore_folder
echo "Extracting the archive into the new folder (-C flag):"
tar -xzvf one_step_backup.tar.gz -C restore_folder/
echo ""
echo "Checking the restored files:"
ls -l restore_folder/important_data/
echo ""

# Cleanup
cd ..
rm -rf "$PLAYGROUND"

# =============================================================================
# 🎉 Congratulations! You're an archiving master!
# =============================================================================
