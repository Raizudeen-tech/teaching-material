#!/bin/bash
# =============================================================================
# Phase 5: Users, Groups & Permissions — Code Examples
# =============================================================================
# This file contains well-commented examples demonstrating user, group,
# and permission concepts in Linux. Run this file to see the output:
#     bash examples.sh
#
# NOTE: Some commands require sudo. Examples that need elevated privileges
# are shown with echo statements to keep things safe.
# =============================================================================


# =============================================================================
# EXAMPLE 1: Who Am I? — User Identity Commands
# =============================================================================
# These commands help you find out who you are on the system.

echo "========================================"
echo "Example 1: Who Am I?"
echo "========================================"

# whoami — prints your current username
echo "Your username: $(whoami)"

# id — shows full identity info (UID, GID, groups)
echo ""
echo "Full identity:"
id

# Individual components
echo ""
echo "Your User ID (UID): $(id -u)"
echo "Your Group ID (GID): $(id -g)"
echo "Your primary group name: $(id -gn)"
echo "All groups you belong to: $(groups)"

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# EXAMPLE 2: Exploring /etc/passwd — The User Database
# =============================================================================
# Every user on the system has a line in /etc/passwd. Let's read it!

echo "========================================"
echo "Example 2: The /etc/passwd File"
echo "========================================"

echo "Your entry in /etc/passwd:"
grep "^$(whoami):" /etc/passwd

echo ""
echo "Breaking down the fields:"
# Read our own entry and split it by ':'
IFS=':' read -r username password uid gid gecos homedir shell <<< "$(grep "^$(whoami):" /etc/passwd)"
echo "  Username:      $username"
echo "  Password field: $password (x = stored in /etc/shadow)"
echo "  UID:           $uid"
echo "  GID:           $gid"
echo "  Full name:     $gecos"
echo "  Home directory: $homedir"
echo "  Default shell:  $shell"

echo ""
echo "Total number of users on this system: $(wc -l < /etc/passwd)"
echo ""
echo "System users (UID < 1000):"
awk -F: '$3 < 1000 { print "  UID " $3 ": " $1 }' /etc/passwd | head -5
echo "  ... (showing first 5 only)"

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# EXAMPLE 3: Exploring /etc/group — Groups on the System
# =============================================================================
# Groups let you share permissions among multiple users.

echo "========================================"
echo "Example 3: The /etc/group File"
echo "========================================"

echo "Groups you belong to:"
groups

echo ""
echo "Your primary group's entry in /etc/group:"
grep "^$(id -gn):" /etc/group

echo ""
echo "Total number of groups on this system: $(wc -l < /etc/group)"

echo ""
echo "Some common system groups:"
for grp in root sudo adm www-data docker; do
    if grep -q "^${grp}:" /etc/group 2>/dev/null; then
        echo "  $grp: $(grep "^${grp}:" /etc/group)"
    fi
done

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# EXAMPLE 4: Understanding ls -l Output
# =============================================================================
# The 'ls -l' output contains a wealth of information. Let's decode it!

echo "========================================"
echo "Example 4: Decoding ls -l Output"
echo "========================================"

# Create a temp directory to work with
TMPDIR=$(mktemp -d /tmp/perm_examples_XXXXXX)

# Create some test files with different types
echo "Hello, World!" > "$TMPDIR/sample.txt"
mkdir "$TMPDIR/mydir"
ln -s "$TMPDIR/sample.txt" "$TMPDIR/mylink"
cp /bin/ls "$TMPDIR/ls_copy" 2>/dev/null || echo "#!/bin/bash" > "$TMPDIR/script.sh"

echo "Contents of our test directory:"
ls -la "$TMPDIR"

echo ""
echo "Let's decode the first regular file:"
echo ""
echo "  -rw-r--r--  1  $(whoami)  $(id -gn)  14  (date)  sample.txt"
echo "  │├──┤├──┤├──┤  │  │        │          │     │       │"
echo "  │ │   │   │    │  │        │          │     │       └── Filename"
echo "  │ │   │   │    │  │        │          │     └── Modification date"
echo "  │ │   │   │    │  │        │          └── Size in bytes"
echo "  │ │   │   │    │  │        └── Group owner"
echo "  │ │   │   │    │  └── User owner"
echo "  │ │   │   │    └── Number of hard links"
echo "  │ │   │   └── Others: r-- (read only)"
echo "  │ │   └── Group: r-- (read only)"
echo "  │ └── Owner: rw- (read + write)"
echo "  └── File type: - (regular file)"
echo ""
echo "File type characters:"
echo "  -  = Regular file"
echo "  d  = Directory"
echo "  l  = Symbolic link"
echo "  b  = Block device"
echo "  c  = Character device"

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# EXAMPLE 5: chmod — Symbolic Mode
# =============================================================================
# Change permissions using human-readable letters.

echo "========================================"
echo "Example 5: chmod — Symbolic Mode"
echo "========================================"

# Create a test file
echo "test content" > "$TMPDIR/myfile.txt"

echo "Starting permissions:"
ls -l "$TMPDIR/myfile.txt"

# Add execute permission for the owner
chmod u+x "$TMPDIR/myfile.txt"
echo ""
echo "After chmod u+x (add execute for owner):"
ls -l "$TMPDIR/myfile.txt"

# Remove write permission for group and others
chmod go-w "$TMPDIR/myfile.txt"
echo ""
echo "After chmod go-w (remove write for group & others):"
ls -l "$TMPDIR/myfile.txt"

# Set exact permissions for everyone
chmod a=r "$TMPDIR/myfile.txt"
echo ""
echo "After chmod a=r (set read-only for all):"
ls -l "$TMPDIR/myfile.txt"

# Multiple changes at once
chmod u=rwx,g=rx,o=r "$TMPDIR/myfile.txt"
echo ""
echo "After chmod u=rwx,g=rx,o=r:"
ls -l "$TMPDIR/myfile.txt"

# Add write for group using +=
chmod g+w "$TMPDIR/myfile.txt"
echo ""
echo "After chmod g+w (add write for group):"
ls -l "$TMPDIR/myfile.txt"

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# EXAMPLE 6: chmod — Octal (Numeric) Mode
# =============================================================================
# Use numbers to set permissions. Remember: 4=read, 2=write, 1=execute.

echo "========================================"
echo "Example 6: chmod — Octal Mode"
echo "========================================"

echo "Quick reference: 4=read, 2=write, 1=execute (add them up!)"
echo ""
echo "  7 = rwx (4+2+1)    read + write + execute"
echo "  6 = rw- (4+2+0)    read + write"
echo "  5 = r-x (4+0+1)    read + execute"
echo "  4 = r-- (4+0+0)    read only"
echo "  0 = --- (0+0+0)    no permissions"
echo ""

# Create test files and set various permissions
echo "test" > "$TMPDIR/public.txt"
echo "test" > "$TMPDIR/private.txt"
echo "test" > "$TMPDIR/shared.txt"
echo "#!/bin/bash" > "$TMPDIR/script.sh"

chmod 644 "$TMPDIR/public.txt"      # rw-r--r--  (common for files)
chmod 600 "$TMPDIR/private.txt"     # rw-------  (private file)
chmod 664 "$TMPDIR/shared.txt"      # rw-rw-r--  (group can write)
chmod 755 "$TMPDIR/script.sh"       # rwxr-xr-x  (executable script)

echo "Common permission patterns:"
echo ""
ls -l "$TMPDIR/public.txt"
echo "  644 → rw-r--r-- → Public file (owner writes, everyone reads)"
echo ""
ls -l "$TMPDIR/private.txt"
echo "  600 → rw------- → Private file (owner only)"
echo ""
ls -l "$TMPDIR/shared.txt"
echo "  664 → rw-rw-r-- → Shared file (owner & group can write)"
echo ""
ls -l "$TMPDIR/script.sh"
echo "  755 → rwxr-xr-x → Executable script (everyone can run)"

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# EXAMPLE 7: Directory Permissions — They Work Differently!
# =============================================================================
# On directories, permissions have special meanings.

echo "========================================"
echo "Example 7: Directory Permissions"
echo "========================================"

echo "On directories, permissions mean different things:"
echo ""
echo "  r (read)    → Can list contents (ls)"
echo "  w (write)   → Can create/delete files inside"
echo "  x (execute) → Can cd into the directory"
echo ""

# Create test directories with different permissions
mkdir -p "$TMPDIR/dir_test/full_access"
mkdir -p "$TMPDIR/dir_test/read_only"
mkdir -p "$TMPDIR/dir_test/no_list"
touch "$TMPDIR/dir_test/full_access/file1.txt"
touch "$TMPDIR/dir_test/read_only/file2.txt"
touch "$TMPDIR/dir_test/no_list/file3.txt"

chmod 755 "$TMPDIR/dir_test/full_access"     # rwxr-xr-x
chmod 555 "$TMPDIR/dir_test/read_only"       # r-xr-xr-x (no write)
chmod 311 "$TMPDIR/dir_test/no_list"         # -wx--x--x (no read = can't list!)

echo "Directory permissions:"
ls -ld "$TMPDIR/dir_test/full_access"
echo "  755 → rwxr-xr-x → Full access (can list, create files, cd into)"
echo ""
ls -ld "$TMPDIR/dir_test/read_only"
echo "  555 → r-xr-xr-x → Read-only (can list & cd, but cannot create/delete files)"
echo ""
ls -ld "$TMPDIR/dir_test/no_list"
echo "  311 → -wx--x--x → Can cd and create files, but CANNOT list contents!"

# Fix permissions for cleanup
chmod 755 "$TMPDIR/dir_test/read_only" "$TMPDIR/dir_test/no_list"

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# EXAMPLE 8: chown and chgrp — Changing Ownership
# =============================================================================
# Changing ownership requires root (sudo). We'll show the commands safely.

echo "========================================"
echo "Example 8: chown and chgrp"
echo "========================================"

echo "Current ownership of our test files:"
ls -l "$TMPDIR/public.txt"

echo ""
echo "chown commands (require sudo):"
echo ""
echo "  sudo chown priya file.txt            # Change owner to 'priya'"
echo "  sudo chown priya:engineering file.txt # Change owner AND group"
echo "  sudo chown :engineering file.txt      # Change group only"
echo "  sudo chown -R rahul:rahul /project/   # Recursive (dir + all contents)"
echo ""
echo "  sudo chgrp developers file.txt       # Change group using chgrp"
echo "  sudo chgrp -R developers /project/   # Recursive group change"

echo ""
echo "Common real-world use cases:"
echo "  sudo chown www-data:www-data /var/www/html/   # Web server files"
echo "  sudo chown -R \$(whoami):\$(whoami) ~/project/  # Take ownership of a project"

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# EXAMPLE 9: umask — Default Permission Control
# =============================================================================
# The umask determines what permissions are REMOVED from new files/dirs.

echo "========================================"
echo "Example 9: umask — Default Permissions"
echo "========================================"

echo "Current umask: $(umask)"
echo "Current umask (symbolic): $(umask -S)"
echo ""

echo "How umask works:"
echo "  Files start with:       666 (rw-rw-rw-)"
echo "  Directories start with: 777 (rwxrwxrwx)"
echo "  Umask REMOVES permissions from these defaults."
echo ""

# Show current umask effect
CURRENT_UMASK=$(umask)
echo "With current umask ($CURRENT_UMASK):"

touch "$TMPDIR/umask_test_file.txt"
mkdir "$TMPDIR/umask_test_dir"
echo "  New file permissions:     $(stat -c '%A (%a)' "$TMPDIR/umask_test_file.txt")"
echo "  New directory permissions: $(stat -c '%A (%a)' "$TMPDIR/umask_test_dir")"

echo ""
echo "Common umask values:"
echo "  022 → Files: 644 (rw-r--r--), Dirs: 755 (rwxr-xr-x)  [default]"
echo "  077 → Files: 600 (rw-------), Dirs: 700 (rwx------)  [private]"
echo "  002 → Files: 664 (rw-rw-r--), Dirs: 775 (rwxrwxr-x)  [group-friendly]"

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# EXAMPLE 10: The stat Command — Detailed File Info
# =============================================================================
# stat shows everything about a file, including permissions in multiple formats.

echo "========================================"
echo "Example 10: stat — Detailed File Info"
echo "========================================"

echo "Detailed info for sample.txt:"
echo ""
stat "$TMPDIR/sample.txt"

echo ""
echo "Useful stat format strings:"
echo "  Permissions (symbolic): $(stat -c '%A' "$TMPDIR/sample.txt")"
echo "  Permissions (octal):    $(stat -c '%a' "$TMPDIR/sample.txt")"
echo "  Owner name:             $(stat -c '%U' "$TMPDIR/sample.txt")"
echo "  Group name:             $(stat -c '%G' "$TMPDIR/sample.txt")"
echo "  Size (bytes):           $(stat -c '%s' "$TMPDIR/sample.txt")"
echo "  File type:              $(stat -c '%F' "$TMPDIR/sample.txt")"

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# EXAMPLE 11: Special Permissions — setuid, setgid, Sticky Bit
# =============================================================================
# These are advanced permissions you'll encounter on system files.

echo "========================================"
echo "Example 11: Special Permissions"
echo "========================================"

echo "=== setuid (4000) ==="
echo "When set on an executable, it runs as the FILE OWNER, not the user running it."
echo ""
echo "Classic example — the passwd command:"
ls -l /usr/bin/passwd 2>/dev/null || echo "  (passwd not found at expected path)"
echo "  Notice the 's' in the owner's execute position (rws)."
echo "  This lets normal users change their own passwords (which requires root access)."
echo ""

echo "=== setgid (2000) ==="
echo "On executables: runs as the file's group."
echo "On directories: new files inherit the directory's group."
echo ""
echo "Example — creating a shared project directory:"
mkdir -p "$TMPDIR/shared_project"
chmod 2775 "$TMPDIR/shared_project"
ls -ld "$TMPDIR/shared_project"
echo "  Notice the 's' in the group's execute position."
echo "  Any file created here inherits the directory's group."
echo ""

echo "=== Sticky Bit (1000) ==="
echo "On directories: users can only delete files they OWN."
echo ""
echo "Classic example — /tmp directory:"
ls -ld /tmp
echo "  Notice the 't' at the end of the permission string."
echo "  Everyone can write to /tmp, but you can only delete YOUR OWN files."

echo ""
echo "Setting special permissions:"
echo "  chmod 4755 program        # setuid"
echo "  chmod 2775 shared_dir/    # setgid on directory"
echo "  chmod 1777 public_dir/    # sticky bit"
echo "  chmod u+s program         # setuid (symbolic)"
echo "  chmod g+s shared_dir/     # setgid (symbolic)"
echo "  chmod +t public_dir/      # sticky bit (symbolic)"

echo ""
echo "-----------------------------------------------------------------------------"
echo ""


# =============================================================================
# EXAMPLE 12: Practical Scenario — Setting Up a Shared Project
# =============================================================================
# A real-world example combining everything we've learned.

echo "========================================"
echo "Example 12: Real-World — Shared Project Setup"
echo "========================================"

echo "Scenario: Rahul and Priya are working on a project together."
echo "They need a shared directory where both can read and write files."
echo ""
echo "Here's how a sysadmin would set this up:"
echo ""
echo "Step 1: Create a group for the project"
echo "  sudo groupadd webproject"
echo ""
echo "Step 2: Add both users to the group"
echo "  sudo usermod -aG webproject rahul"
echo "  sudo usermod -aG webproject priya"
echo ""
echo "Step 3: Create the shared directory"
echo "  sudo mkdir /projects/webapp"
echo ""
echo "Step 4: Set ownership"
echo "  sudo chown root:webproject /projects/webapp"
echo ""
echo "Step 5: Set permissions with setgid (so new files inherit the group)"
echo "  sudo chmod 2775 /projects/webapp"
echo ""
echo "Result:"
echo "  drwxrwsr-x 2 root webproject 4096 ... /projects/webapp"
echo "  │     │"
echo "  │     └── setgid ('s') — new files automatically belong to 'webproject' group"
echo "  └── rwx for owner and group, r-x for others"
echo ""
echo "Now both Rahul and Priya can create and edit files in this directory!"

echo ""


# =============================================================================
# Cleanup
# =============================================================================
echo "========================================"
echo "Cleaning up temporary files..."
echo "========================================"
rm -rf "$TMPDIR"
echo "Done! Temporary directory removed."
echo ""
echo "========================================"
echo "End of Examples! Now try the exercises."
echo "========================================"
