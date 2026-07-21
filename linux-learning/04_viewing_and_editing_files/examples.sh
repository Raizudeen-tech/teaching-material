#!/bin/bash
# =============================================================================
# Phase 4: Viewing & Editing Files — Examples
# =============================================================================
# This file demonstrates:
#   - Viewing files (cat, less, head, tail)
#   - Analyzing files (wc, sort, uniq, cut)
# =============================================================================

# Setup: Let's create some files to work with
PLAYGROUND="phase4_playground"
mkdir -p "$PLAYGROUND"
cd "$PLAYGROUND" || exit

# Create a sample list of names
echo -e "Rahul\nPriya\nAmit\nRahul\nSneha\nAmit\nVikram\nPriya" > names.txt

# Create a sample CSV file
echo -e "Name,Age,City\nRahul,25,Mumbai\nPriya,28,Delhi\nAmit,22,Bangalore" > data.csv

# Create a slightly longer file
echo "Line 1" > long_file.txt
for i in {2..20}; do
    echo "This is line number $i" >> long_file.txt
done


# -----------------------------------------------------------------------------
# Example 1: Viewing whole files (cat)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 1: Using cat"
echo "========================================"
echo "Contents of names.txt:"
cat names.txt
echo ""

echo "Contents with line numbers (cat -n):"
cat -n names.txt
echo ""


# -----------------------------------------------------------------------------
# Example 2: Peeking at the start (head)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 2: Using head"
echo "========================================"
echo "First 3 lines of long_file.txt:"
head -n 3 long_file.txt
echo ""


# -----------------------------------------------------------------------------
# Example 3: Peeking at the end (tail)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 3: Using tail"
echo "========================================"
echo "Last 4 lines of long_file.txt:"
tail -n 4 long_file.txt
echo ""


# -----------------------------------------------------------------------------
# Example 4: Counting lines and words (wc)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 4: Using wc (Word Count)"
echo "========================================"
echo "Total lines, words, and characters in long_file.txt:"
wc long_file.txt

echo "Just the line count (wc -l):"
wc -l long_file.txt
echo ""


# -----------------------------------------------------------------------------
# Example 5: Sorting text (sort)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 5: Using sort"
echo "========================================"
echo "Original names list:"
cat names.txt
echo "---"
echo "Alphabetically sorted:"
sort names.txt
echo "---"
echo "Reverse alphabetical (sort -r):"
sort -r names.txt
echo ""


# -----------------------------------------------------------------------------
# Example 6: Finding unique lines (uniq)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 6: Using uniq"
echo "========================================"
echo "Note: uniq only removes ADJACENT duplicates."
echo "If we just run uniq on names.txt, it doesn't work perfectly:"
uniq names.txt
echo "---"
echo "To fix this, we sort it FIRST, then pipe to uniq (sort | uniq):"
sort names.txt | uniq
echo ""


# -----------------------------------------------------------------------------
# Example 7: Extracting columns (cut)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 7: Using cut"
echo "========================================"
echo "Original CSV data:"
cat data.csv
echo "---"
echo "Extracting just the Names (Field 1, delimited by comma):"
cut -d ',' -f 1 data.csv
echo "---"
echo "Extracting Names and Cities (Fields 1 and 3):"
cut -d ',' -f 1,3 data.csv
echo ""


# -----------------------------------------------------------------------------
# Example 8: Comparing files (diff)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 8: Using diff"
echo "========================================"
echo "Creating two slightly different files..."
echo -e "Apple\nBanana\nCherry" > list1.txt
echo -e "Apple\nBlueberry\nCherry" > list2.txt

echo "Difference between list1 and list2:"
diff list1.txt list2.txt
echo "('<' means it's in file 1, '>' means it's in file 2)"
echo ""


# Cleanup playground
cd ..
rm -rf "$PLAYGROUND"

# =============================================================================
# 🎉 Congratulations! You've learned how to inspect and process text files!
# =============================================================================
