#!/bin/bash
# =============================================================================
# Phase 3: Working with Files & Directories — Solutions
# =============================================================================
# These are sample solutions. Your answers may differ and still be correct!
# There are often multiple ways to solve a problem in Linux.
# =============================================================================

# -----------------------------------------------------------------------------
# Exercise 1: File Creation
# -----------------------------------------------------------------------------
touch apple.txt banana.txt cherry.txt

# Alternative approach (one by one):
# touch apple.txt
# touch banana.txt
# touch cherry.txt


# -----------------------------------------------------------------------------
# Exercise 2: Directory Creation
# -----------------------------------------------------------------------------
mkdir fruits
mkdir -p vehicles/cars/sports


# -----------------------------------------------------------------------------
# Exercise 3: Moving Files
# -----------------------------------------------------------------------------
mv apple.txt banana.txt fruits/

# Alternative approach (one by one):
# mv apple.txt fruits/
# mv banana.txt fruits/


# -----------------------------------------------------------------------------
# Exercise 4: Renaming Files
# -----------------------------------------------------------------------------
mv cherry.txt strawberry.txt


# -----------------------------------------------------------------------------
# Exercise 5: Copying
# -----------------------------------------------------------------------------
cp strawberry.txt fruits/
cp -r fruits fruits_backup


# -----------------------------------------------------------------------------
# Exercise 6: Wildcards
# -----------------------------------------------------------------------------
# The setup files were created for you:
# touch script1.sh script2.sh image1.png image2.png

mv *.sh fruits/


# -----------------------------------------------------------------------------
# Exercise 7: Symbolic Links
# -----------------------------------------------------------------------------
ln -s vehicles/cars/sports fast_cars


# -----------------------------------------------------------------------------
# Exercise 8: Deletion
# -----------------------------------------------------------------------------
rm image1.png
rm -r fruits_backup

# Note: You can use -rf if you want to be forceful, but -r is safer.
# rm -rf fruits_backup
