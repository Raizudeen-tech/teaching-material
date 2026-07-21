#!/bin/bash
# =============================================================================
# Phase 5: Users, Groups & Permissions — Solutions
# =============================================================================
# Complete solutions to all exercises. Try to solve them yourself first!
# =============================================================================

EXERCISE_DIR=$(mktemp -d /tmp/perm_solutions_XXXXXX)
echo "Working directory: $EXERCISE_DIR"
echo ""


# =============================================================================
# SOLUTION 1: Identity Check
# =============================================================================

echo "========================================"
echo "Solution 1: Identity Check"
echo "========================================"

echo "Username: $(whoami)"
echo "UID: $(id -u)"
echo "Primary Group: $(id -gn)"
echo "All Groups: $(groups)"

# Alternative approach using only the 'id' command:
# echo "Username: $(id -un)"
# echo "UID: $(id -u)"
# echo "Primary Group: $(id -gn)"
# echo "All Groups: $(id -Gn)"

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# SOLUTION 2: Reading /etc/passwd
# =============================================================================

echo "========================================"
echo "Solution 2: Reading /etc/passwd"
echo "========================================"

# a) Your entry in /etc/passwd
echo "a) Your /etc/passwd entry:"
grep "^$(whoami):" /etc/passwd

echo ""

# b) Users with /bin/bash shell
echo "b) Number of users with /bin/bash shell:"
grep -c "/bin/bash$" /etc/passwd

# Alternative: grep "/bin/bash" /etc/passwd | wc -l

echo ""

# c) First 5 usernames
echo "c) First 5 usernames:"
cut -d: -f1 /etc/passwd | head -5

# Alternative using awk:
# awk -F: '{ print $1 }' /etc/passwd | head -5

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# SOLUTION 3: Permission Reading
# =============================================================================

echo "========================================"
echo "Solution 3: Permission Reading"
echo "========================================"

# Create files
touch "$EXERCISE_DIR/public.txt"
touch "$EXERCISE_DIR/private.txt"
touch "$EXERCISE_DIR/script.sh"
mkdir -p "$EXERCISE_DIR/shared"

# Set permissions (octal method)
chmod 644 "$EXERCISE_DIR/public.txt"
chmod 600 "$EXERCISE_DIR/private.txt"
chmod 755 "$EXERCISE_DIR/script.sh"
chmod 770 "$EXERCISE_DIR/shared"

# Alternative: symbolic method
# chmod u=rw,g=r,o=r "$EXERCISE_DIR/public.txt"
# chmod u=rw,go= "$EXERCISE_DIR/private.txt"
# chmod u=rwx,g=rx,o=rx "$EXERCISE_DIR/script.sh"
# chmod u=rwx,g=rwx,o= "$EXERCISE_DIR/shared"

echo "File permissions (ls -l):"
ls -l "$EXERCISE_DIR/public.txt"
ls -l "$EXERCISE_DIR/private.txt"
ls -l "$EXERCISE_DIR/script.sh"
ls -ld "$EXERCISE_DIR/shared"

echo ""
echo "Octal permissions (stat):"
stat -c '%a %n' "$EXERCISE_DIR/public.txt"
stat -c '%a %n' "$EXERCISE_DIR/private.txt"
stat -c '%a %n' "$EXERCISE_DIR/script.sh"
stat -c '%a %n' "$EXERCISE_DIR/shared"

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# SOLUTION 4: Symbolic chmod
# =============================================================================

echo "========================================"
echo "Solution 4: Symbolic chmod"
echo "========================================"

echo "test content" > "$EXERCISE_DIR/symbolic_test.txt"
chmod 644 "$EXERCISE_DIR/symbolic_test.txt"
echo "Starting: $(stat -c '%A (%a)' "$EXERCISE_DIR/symbolic_test.txt")"

# a) Add execute for owner: rw-r--r-- → rwxr--r--
chmod u+x "$EXERCISE_DIR/symbolic_test.txt"
echo "After a) chmod u+x:  $(stat -c '%A (%a)' "$EXERCISE_DIR/symbolic_test.txt")"

# b) Add write for group: rwxr--r-- → rwxrw-r--
chmod g+w "$EXERCISE_DIR/symbolic_test.txt"
echo "After b) chmod g+w:  $(stat -c '%A (%a)' "$EXERCISE_DIR/symbolic_test.txt")"

# c) Remove read from others: rwxrw-r-- → rwxrw----
chmod o-r "$EXERCISE_DIR/symbolic_test.txt"
echo "After c) chmod o-r:  $(stat -c '%A (%a)' "$EXERCISE_DIR/symbolic_test.txt")"

# d) Set others to execute only: rwxrw---- → rwxrw---x
chmod o=x "$EXERCISE_DIR/symbolic_test.txt"
echo "After d) chmod o=x:  $(stat -c '%A (%a)' "$EXERCISE_DIR/symbolic_test.txt")"

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# SOLUTION 5: Octal chmod
# =============================================================================

echo "========================================"
echo "Solution 5: Octal chmod"
echo "========================================"

touch "$EXERCISE_DIR/octal_a.txt" "$EXERCISE_DIR/octal_b.txt" "$EXERCISE_DIR/octal_c.txt"
mkdir -p "$EXERCISE_DIR/octal_d"

# a) rwxr-xr-x = 755
chmod 755 "$EXERCISE_DIR/octal_a.txt"

# b) rw-rw---- = 660
chmod 660 "$EXERCISE_DIR/octal_b.txt"

# c) r-x------ = 500
chmod 500 "$EXERCISE_DIR/octal_c.txt"

# d) rwxrwxrwt = 1777 (sticky bit = 1000 + 777)
chmod 1777 "$EXERCISE_DIR/octal_d"

echo "Verification:"
stat -c '%a %A %n' "$EXERCISE_DIR"/octal_*

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# SOLUTION 6: Permission Effects
# =============================================================================

echo "========================================"
echo "Solution 6: Permission Effects"
echo "========================================"

# a) Read-only file test
echo "--- Test a: Read-only file ---"
echo "original content" > "$EXERCISE_DIR/readonly.txt"
chmod a-w "$EXERCISE_DIR/readonly.txt"
echo "Trying to write to read-only file..."
echo "new content" >> "$EXERCISE_DIR/readonly.txt" 2>&1 || echo "❌ Permission denied! Cannot write to read-only file (exit code: $?)"
# Restore for cleanup
chmod u+w "$EXERCISE_DIR/readonly.txt"

echo ""

# b) Non-executable script test
echo "--- Test b: Non-executable script ---"
echo '#!/bin/bash' > "$EXERCISE_DIR/noexec.sh"
echo 'echo "Hello from script!"' >> "$EXERCISE_DIR/noexec.sh"
chmod a-x "$EXERCISE_DIR/noexec.sh"
echo "Trying to run non-executable script..."
"$EXERCISE_DIR/noexec.sh" 2>&1 || echo "❌ Permission denied! Cannot execute (exit code: $?)"
echo "But you CAN run it with: bash $EXERCISE_DIR/noexec.sh"
bash "$EXERCISE_DIR/noexec.sh"

echo ""

# c) Non-readable directory test
echo "--- Test c: Non-readable directory ---"
mkdir -p "$EXERCISE_DIR/noread_dir"
echo "secret" > "$EXERCISE_DIR/noread_dir/secret.txt"
chmod a-r "$EXERCISE_DIR/noread_dir"
echo "Trying to list non-readable directory..."
ls "$EXERCISE_DIR/noread_dir" 2>&1 || echo "❌ Cannot list! (exit code: $?)"
echo ""
echo "But if we know the filename, we can still access it (because x is still set):"
cat "$EXERCISE_DIR/noread_dir/secret.txt" 2>&1 || echo "❌ Cannot access file either"
# Restore for cleanup
chmod a+r "$EXERCISE_DIR/noread_dir"

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# SOLUTION 7: umask Calculation
# =============================================================================

echo "========================================"
echo "Solution 7: umask Calculation"
echo "========================================"

# a) Current umask
echo "a) Current umask: $(umask)"
echo "   Symbolic form: $(umask -S)"

echo ""

# b) Calculate expected permissions
CURRENT_UMASK=$(umask)
echo "b) With umask $CURRENT_UMASK:"
echo "   New files will get:       $(printf '%o' $((0666 & ~0$CURRENT_UMASK))) (666 - $CURRENT_UMASK)"
echo "   New directories will get: $(printf '%o' $((0777 & ~0$CURRENT_UMASK))) (777 - $CURRENT_UMASK)"

echo ""

# c) Set umask to 077 and test
echo "c) Testing with umask 077:"
umask 077
touch "$EXERCISE_DIR/private_file.txt"
mkdir "$EXERCISE_DIR/private_dir"
echo "   New file:      $(stat -c '%A (%a)' "$EXERCISE_DIR/private_file.txt")"
echo "   New directory:  $(stat -c '%A (%a)' "$EXERCISE_DIR/private_dir")"

echo ""

# d) Set umask back to 022 and test
echo "d) Testing with umask 022:"
umask 022
touch "$EXERCISE_DIR/normal_file.txt"
mkdir "$EXERCISE_DIR/normal_dir"
echo "   New file:      $(stat -c '%A (%a)' "$EXERCISE_DIR/normal_file.txt")"
echo "   New directory:  $(stat -c '%A (%a)' "$EXERCISE_DIR/normal_dir")"

echo ""

# e) Explain why files don't get execute by default
echo "e) Why files don't get execute by default:"
echo "   Files start with 666 (rw-rw-rw-), NOT 777."
echo "   This is a SECURITY measure — you don't want random files"
echo "   to be accidentally executable. You must explicitly add execute"
echo "   permission with chmod +x when you intend a file to be a script."
echo "   Directories start with 777 because 'x' on a directory means"
echo "   'can cd into it', which is almost always needed."

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# SOLUTION 8: Decode Permission Strings
# =============================================================================

echo "========================================"
echo "Solution 8: Decode Permission Strings"
echo "========================================"

echo "a) -rwxr-x--- = 750"
echo "   Type: Regular file (-)"
echo "   Owner: read, write, execute (rwx = 7)"
echo "   Group: read, execute (r-x = 5)"
echo "   Others: no permissions (--- = 0)"

echo ""

echo "b) -rw-rw-r-- = 664"
echo "   Type: Regular file (-)"
echo "   Owner: read, write (rw- = 6)"
echo "   Group: read, write (rw- = 6)"
echo "   Others: read only (r-- = 4)"

echo ""

echo "c) drwxrwsr-x = 2775"
echo "   Type: Directory (d)"
echo "   Owner: read, write, execute (rwx = 7)"
echo "   Group: read, write, execute (rws = 7) + setgid (s = 2000)"
echo "   Others: read, execute (r-x = 5)"
echo "   Special: setgid bit is set (the 's' in group execute position)"
echo "   Effect: New files created here inherit the directory's group"

echo ""

echo "d) -rwsr-xr-x = 4755"
echo "   Type: Regular file (-)"
echo "   Owner: read, write, execute (rws = 7) + setuid (s = 4000)"
echo "   Group: read, execute (r-x = 5)"
echo "   Others: read, execute (r-x = 5)"
echo "   Special: setuid bit is set (the 's' in owner execute position)"
echo "   Effect: When run, this program executes as the FILE OWNER, not the user"

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# SOLUTION 9: Security Audit
# =============================================================================

echo "========================================"
echo "Solution 9: Security Audit"
echo "========================================"

mkdir -p "$EXERCISE_DIR/audit"

# Create files
touch "$EXERCISE_DIR/audit/config.conf"
touch "$EXERCISE_DIR/audit/database.key"
touch "$EXERCISE_DIR/audit/deploy.sh"
touch "$EXERCISE_DIR/audit/public_page.html"

# Set correct permissions
chmod 640 "$EXERCISE_DIR/audit/config.conf"
chmod 600 "$EXERCISE_DIR/audit/database.key"
chmod 750 "$EXERCISE_DIR/audit/deploy.sh"
chmod 644 "$EXERCISE_DIR/audit/public_page.html"

# Audit function
audit_file() {
    local file="$1"
    local expected="$2"
    local actual
    actual=$(stat -c '%a' "$file")
    local basename
    basename=$(basename "$file")
    
    if [ "$actual" = "$expected" ]; then
        echo "  ✅ $basename: CORRECT (expected $expected, got $actual)"
    else
        echo "  ❌ $basename: WRONG (expected $expected, got $actual)"
    fi
}

echo "Security Audit Report:"
audit_file "$EXERCISE_DIR/audit/config.conf" "640"
audit_file "$EXERCISE_DIR/audit/database.key" "600"
audit_file "$EXERCISE_DIR/audit/deploy.sh" "750"
audit_file "$EXERCISE_DIR/audit/public_page.html" "644"

# Alternative approach — using an associative array:
# declare -A EXPECTED=(
#     ["config.conf"]="640"
#     ["database.key"]="600"
#     ["deploy.sh"]="750"
#     ["public_page.html"]="644"
# )
# for file in "${!EXPECTED[@]}"; do
#     actual=$(stat -c '%a' "$EXERCISE_DIR/audit/$file")
#     expected="${EXPECTED[$file]}"
#     if [ "$actual" = "$expected" ]; then
#         echo "  ✅ $file: CORRECT ($actual)"
#     else
#         echo "  ❌ $file: WRONG (expected $expected, got $actual)"
#     fi
# done

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# SOLUTION 10: Find Permission Patterns
# =============================================================================

echo "========================================"
echo "Solution 10: Find Permission Patterns"
echo "========================================"

# a) Files with setuid in /usr/bin (show first 5)
echo "a) Files with setuid in /usr/bin:"
find /usr/bin -perm -4000 -type f 2>/dev/null | head -5
echo "   (showing first 5 results)"

# Alternative: find /usr/bin -perm -u+s -type f 2>/dev/null | head -5

echo ""

# b) Create world-writable files and find them
echo "b) World-writable files:"
touch "$EXERCISE_DIR/world1.txt" "$EXERCISE_DIR/world2.txt" "$EXERCISE_DIR/safe.txt"
chmod o+w "$EXERCISE_DIR/world1.txt" "$EXERCISE_DIR/world2.txt"
chmod 644 "$EXERCISE_DIR/safe.txt"

echo "   Finding world-writable files in exercise dir:"
find "$EXERCISE_DIR" -maxdepth 1 -perm -o=w -type f 2>/dev/null
# Alternative: find "$EXERCISE_DIR" -maxdepth 1 -perm -002 -type f

echo ""

# c) Files NOT readable by others
echo "c) Files not readable by others:"
touch "$EXERCISE_DIR/perm_test_"{1..5}.txt
chmod 600 "$EXERCISE_DIR/perm_test_1.txt"   # Not readable by others
chmod 640 "$EXERCISE_DIR/perm_test_2.txt"   # Not readable by others
chmod 644 "$EXERCISE_DIR/perm_test_3.txt"   # Readable by others
chmod 700 "$EXERCISE_DIR/perm_test_4.txt"   # Not readable by others
chmod 755 "$EXERCISE_DIR/perm_test_5.txt"   # Readable by others

echo "   Files NOT readable by others:"
find "$EXERCISE_DIR" -maxdepth 1 -name "perm_test_*" ! -perm -o=r -type f
# Alternative: find "$EXERCISE_DIR" -maxdepth 1 -name "perm_test_*" ! -perm -004 -type f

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
echo "Done!"
echo ""
echo "========================================"
echo "End of Solutions!"
echo "========================================"
