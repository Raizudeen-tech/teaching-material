#!/bin/bash
# =============================================================================
# Phase 5: Users, Groups & Permissions — Exercises
# =============================================================================
# Complete each exercise by writing your commands where it says "YOUR CODE HERE".
# Test your solutions by running this file:
#     bash exercises.sh
#
# Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Challenging
#
# IMPORTANT: These exercises are designed to be safe — they use temporary
# directories and don't require sudo. You can run them without fear!
# =============================================================================

# Create a temporary workspace for all exercises
EXERCISE_DIR=$(mktemp -d /tmp/perm_exercises_XXXXXX)
echo "Working directory: $EXERCISE_DIR"
echo ""


# =============================================================================
# EXERCISE 1: Identity Check ⭐
# =============================================================================
# Print the following information about yourself:
#   a) Your username
#   b) Your User ID (UID)
#   c) Your primary group name
#   d) All the groups you belong to
#
# Expected output format:
#   Username: rahul
#   UID: 1000
#   Primary Group: rahul
#   All Groups: rahul sudo docker
#
# Hint: Use whoami, id -u, id -gn, and groups commands.

echo "========================================"
echo "Exercise 1: Identity Check"
echo "========================================"

# YOUR CODE HERE

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# EXERCISE 2: Reading /etc/passwd ⭐
# =============================================================================
# a) Find your own entry in /etc/passwd and display it
# b) Count how many users have /bin/bash as their shell
# c) Display only the usernames (first field) of the first 5 users in /etc/passwd
#
# Hint: Use grep for (a), grep with wc for (b), and cut or awk for (c).

echo "========================================"
echo "Exercise 2: Reading /etc/passwd"
echo "========================================"

# a) Your entry in /etc/passwd
echo "a) Your /etc/passwd entry:"
# YOUR CODE HERE

echo ""

# b) Users with /bin/bash shell
echo "b) Number of users with /bin/bash shell:"
# YOUR CODE HERE

echo ""

# c) First 5 usernames
echo "c) First 5 usernames:"
# YOUR CODE HERE

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# EXERCISE 3: Permission Reading ⭐⭐
# =============================================================================
# Create the following files in $EXERCISE_DIR and then use ls -l to verify:
#   a) A file called "public.txt" with permissions rw-r--r-- (644)
#   b) A file called "private.txt" with permissions rw------- (600)
#   c) A file called "script.sh" with permissions rwxr-xr-x (755)
#   d) A directory called "shared/" with permissions rwxrwx--- (770)
#
# Then use stat to show the octal permissions of each.
#
# Hint: Create files with touch, directories with mkdir, then use chmod.

echo "========================================"
echo "Exercise 3: Permission Reading"
echo "========================================"

# YOUR CODE HERE
# Step 1: Create the files and directory
# Step 2: Set the permissions using chmod (use either symbolic or octal mode)
# Step 3: Show results with ls -l
# Step 4: Show octal permissions with stat -c '%a %n'

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# EXERCISE 4: Symbolic chmod ⭐⭐
# =============================================================================
# Start with a file that has permissions rw-r--r-- (644).
# Use SYMBOLIC chmod (not octal!) to make the following changes ONE AT A TIME:
#   a) Add execute permission for the owner → rwxr--r--
#   b) Add write permission for the group  → rwxrw-r--
#   c) Remove read permission from others  → rwxrw----
#   d) Set others to have only execute     → rwxrw---x
#
# Print the permissions after each change using ls -l.
#
# Hint: Use chmod u+x, g+w, o-r, o=x

echo "========================================"
echo "Exercise 4: Symbolic chmod"
echo "========================================"

# Create the starting file
echo "test content" > "$EXERCISE_DIR/symbolic_test.txt"
chmod 644 "$EXERCISE_DIR/symbolic_test.txt"
echo "Starting: $(ls -l "$EXERCISE_DIR/symbolic_test.txt")"

# a) Add execute for owner
# YOUR CODE HERE
echo "After a): $(ls -l "$EXERCISE_DIR/symbolic_test.txt")"

# b) Add write for group
# YOUR CODE HERE
echo "After b): $(ls -l "$EXERCISE_DIR/symbolic_test.txt")"

# c) Remove read from others
# YOUR CODE HERE
echo "After c): $(ls -l "$EXERCISE_DIR/symbolic_test.txt")"

# d) Set others to execute only
# YOUR CODE HERE
echo "After d): $(ls -l "$EXERCISE_DIR/symbolic_test.txt")"

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# EXERCISE 5: Octal chmod ⭐⭐
# =============================================================================
# Translate the following permission strings to octal and apply them:
#   a) rwxr-xr-x → ??? → Apply to "$EXERCISE_DIR/octal_a.txt"
#   b) rw-rw---- → ??? → Apply to "$EXERCISE_DIR/octal_b.txt"
#   c) r-x------ → ??? → Apply to "$EXERCISE_DIR/octal_c.txt"
#   d) rwxrwxrwt → ??? → Apply to "$EXERCISE_DIR/octal_d/" (directory with sticky bit)
#
# After setting each, verify with stat -c '%a %A %n'
#
# Hint: r=4, w=2, x=1, sticky bit=1 (prefix), setgid=2 (prefix), setuid=4 (prefix)

echo "========================================"
echo "Exercise 5: Octal chmod"
echo "========================================"

# Create the test files
touch "$EXERCISE_DIR/octal_a.txt" "$EXERCISE_DIR/octal_b.txt" "$EXERCISE_DIR/octal_c.txt"
mkdir -p "$EXERCISE_DIR/octal_d"

# a) rwxr-xr-x = ???
# YOUR CODE HERE

# b) rw-rw---- = ???
# YOUR CODE HERE

# c) r-x------ = ???
# YOUR CODE HERE

# d) rwxrwxrwt = ??? (hint: sticky bit adds 1000)
# YOUR CODE HERE

# Verify all
echo "Verification:"
stat -c '%a %A %n' "$EXERCISE_DIR"/octal_*

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# EXERCISE 6: Permission Effects ⭐⭐
# =============================================================================
# Demonstrate what happens when you remove specific permissions:
#   a) Create a file "readonly.txt" with some content. Remove write permission.
#      Try to append text to it (use echo >> ). What happens?
#   b) Create a script "noexec.sh" with the content "echo Hello". Remove execute.
#      Try to run it with ./noexec.sh. What happens?
#   c) Create a directory "noread_dir/". Put a file inside it. Remove read from dir.
#      Try to list the directory with ls. What happens?
#      Can you still access the file inside by name?
#
# Use the exit codes ($?) and error messages to explain what happens.

echo "========================================"
echo "Exercise 6: Permission Effects"
echo "========================================"

# a) Read-only file test
echo "--- Test a: Read-only file ---"
# YOUR CODE HERE
# Create file, remove write, try to write, show error

echo ""

# b) Non-executable script test
echo "--- Test b: Non-executable script ---"
# YOUR CODE HERE
# Create script, remove execute, try to run it, show error

echo ""

# c) Non-readable directory test
echo "--- Test c: Non-readable directory ---"
# YOUR CODE HERE
# Create dir with file, remove read from dir, try to list, try to access file by name

# IMPORTANT: Restore permissions for cleanup!
chmod 755 "$EXERCISE_DIR/noread_dir" 2>/dev/null

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# EXERCISE 7: umask Calculation ⭐⭐⭐
# =============================================================================
# a) Display the current umask value
# b) Calculate (and echo) what permissions new files and directories will get
#    with the current umask
# c) Temporarily set umask to 077, create a file and directory, show their
#    permissions
# d) Set umask back to 022, create another file, show its permissions
# e) Explain (using echo) why files don't get execute by default
#
# Hint: Default file = 666, default dir = 777, subtract umask

echo "========================================"
echo "Exercise 7: umask Calculation"
echo "========================================"

# a) Current umask
# YOUR CODE HERE

# b) Calculate expected permissions
# YOUR CODE HERE

# c) Set umask to 077 and test
# YOUR CODE HERE

# d) Set umask back to 022 and test
# YOUR CODE HERE

# e) Explain why files don't get execute by default
# YOUR CODE HERE

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# EXERCISE 8: Decode Permission Strings ⭐⭐
# =============================================================================
# For each of the following permission strings, echo:
#   1. The octal value
#   2. What the owner can do
#   3. What the group can do
#   4. What others can do
#
# Permission strings to decode:
#   a) -rwxr-x---
#   b) -rw-rw-r--
#   c) drwxrwsr-x
#   d) -rwsr-xr-x
#
# Example format:
#   echo "a) -rwxr-x--- = 750"
#   echo "   Owner: read, write, execute"
#   echo "   Group: read, execute"
#   echo "   Others: no permissions"

echo "========================================"
echo "Exercise 8: Decode Permission Strings"
echo "========================================"

# a) -rwxr-x---
# YOUR CODE HERE

# b) -rw-rw-r--
# YOUR CODE HERE

# c) drwxrwsr-x (note the 's' — what special permission is this?)
# YOUR CODE HERE

# d) -rwsr-xr-x (note the 's' — what special permission is this?)
# YOUR CODE HERE

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# EXERCISE 9: Security Audit ⭐⭐⭐
# =============================================================================
# You've been asked to perform a basic security audit on a set of files.
# Create the following files in $EXERCISE_DIR/audit/:
#   - config.conf (should be 640 — owner read/write, group read, others nothing)
#   - database.key (should be 600 — owner read/write only)
#   - deploy.sh (should be 750 — owner all, group read/exec, others nothing)
#   - public_page.html (should be 644 — owner read/write, everyone else read)
#
# After creating them, write a small script that checks each file's actual
# permissions and reports whether they are ✅ CORRECT or ❌ WRONG.
#
# Hint: Use stat -c '%a' to get octal permissions and compare with expected values.

echo "========================================"
echo "Exercise 9: Security Audit"
echo "========================================"

mkdir -p "$EXERCISE_DIR/audit"

# YOUR CODE HERE
# Step 1: Create the files
# Step 2: Set the correct permissions
# Step 3: Write a check for each file
#   Example:
#   ACTUAL=$(stat -c '%a' "$EXERCISE_DIR/audit/config.conf")
#   if [ "$ACTUAL" = "640" ]; then echo "✅ config.conf: CORRECT ($ACTUAL)"; fi

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# EXERCISE 10: Find Permission Patterns ⭐⭐⭐
# =============================================================================
# Use the find command with permission flags to discover files:
#   a) Find all files in /usr/bin that have the setuid bit set
#      (Hint: find /usr/bin -perm -4000)
#   b) Find all files in $EXERCISE_DIR that are world-writable
#      (Hint: find ... -perm -o=w)
#   c) Create 5 files with different permissions, then use find to list
#      only the ones that are NOT readable by others
#      (Hint: find ... ! -perm -o=r)
#
# Note: Part (a) may require the files to exist on your system.

echo "========================================"
echo "Exercise 10: Find Permission Patterns"
echo "========================================"

# a) Files with setuid in /usr/bin (show first 5)
echo "a) Files with setuid in /usr/bin:"
# YOUR CODE HERE

echo ""

# b) Create some world-writable files and find them
echo "b) World-writable files:"
# YOUR CODE HERE

echo ""

# c) Files NOT readable by others
echo "c) Files not readable by others:"
# YOUR CODE HERE

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# Cleanup
# =============================================================================
echo "========================================"
echo "Cleaning up..."
echo "========================================"
rm -rf "$EXERCISE_DIR"
echo "Done! Exercise directory removed."
echo ""
echo "========================================"
echo "Great job! Check solutions.sh to compare your answers."
echo "========================================"
