# Phase 5: Users, Groups & Permissions

Welcome to one of the most important phases in your Linux journey! 🎉 Understanding **users, groups, and permissions** is what separates a casual Linux user from someone who truly understands the system. Every file, every process, and every action on a Linux system is governed by permissions. Let's master this together!

---

## 🎯 What You'll Learn

- Identify who you are on the system (`whoami`, `id`)
- Understand the user and group system (`/etc/passwd`, `/etc/group`)
- Switch users and run commands with elevated privileges (`su`, `sudo`)
- Read and understand `ls -l` output completely
- Modify file permissions using **symbolic** and **octal** (numeric) modes with `chmod`
- Change file ownership with `chown` and `chgrp`
- Control default permissions with `umask`
- Understand special permissions: **setuid**, **setgid**, and **sticky bit**

---

## 📚 Key Concepts

### 1. Who Am I? — Identifying Users

Before you can manage permissions, you need to know **who you are** on the system.

> 💡 **Analogy:** Think of logging into a Linux system like entering an office building. Your **username** is your employee name, your **UID** is your employee ID badge number, and your **groups** are the departments you belong to.

```bash
# Who am I?
whoami          # Prints your username (e.g., "rahul")

# Full identity details — UID, GID, and all groups
id              # uid=1000(rahul) gid=1000(rahul) groups=1000(rahul),27(sudo)

# Just the user ID
id -u           # 1000

# Just the group name
id -gn          # rahul
```

### 2. Users and the `/etc/passwd` File

Every user on the system has an entry in `/etc/passwd`. This file is readable by everyone (it doesn't store actual passwords anymore — those are in `/etc/shadow`).

```bash
# View your own entry
grep "^$(whoami):" /etc/passwd
# rahul:x:1000:1000:Rahul Sharma,,,:/home/rahul:/bin/bash
```

Each field is separated by `:` — here's what they mean:

| Field | Example | Meaning |
|-------|---------|---------|
| Username | `rahul` | Login name |
| Password | `x` | `x` means password is stored in `/etc/shadow` |
| UID | `1000` | User ID number (0 = root) |
| GID | `1000` | Primary group ID |
| GECOS | `Rahul Sharma,,,` | Full name and info |
| Home Dir | `/home/rahul` | User's home directory |
| Shell | `/bin/bash` | Default login shell |

### 3. Groups and the `/etc/group` File

Groups allow you to organize users and grant permissions to multiple people at once.

> 💡 **Analogy:** Groups are like **departments** in an office. The "finance" group can access financial documents, the "engineering" group can access code repositories. One person (user) can belong to multiple departments (groups).

```bash
# View groups you belong to
groups                  # rahul sudo docker

# View all groups on the system
cat /etc/group

# View details of a specific group
grep "^sudo:" /etc/group
# sudo:x:27:rahul
```

### 4. Switching Users — `su` and `sudo`

```bash
# Switch to another user (you need their password)
su priya                # Switch to user 'priya'
su -                    # Switch to root with root's environment

# Run a single command as root (you need YOUR password)
sudo apt update         # Run 'apt update' with root privileges
sudo -i                 # Open an interactive root shell
```

> ⚠️ **Warning:** Never stay logged in as root unnecessarily. Use `sudo` for individual commands — it's safer and creates an audit trail.

### 5. Understanding `ls -l` Output — The Permission String

This is the heart of Linux permissions. Let's decode the output of `ls -l`:

```
-rwxr-xr-- 1 rahul engineering 4096 Jul 15 10:30 report.sh
│├─┤├─┤├─┤   │     │            │         │         │
│ │   │  │   │     │            │         │         └── Filename
│ │   │  │   │     │            │         └── Modification time
│ │   │  │   │     │            └── File size (bytes)
│ │   │  │   │     └── Group owner
│ │   │  │   └── User owner
│ │   │  └── Others permissions (r--)
│ │   └── Group permissions (r-x)
│ └── Owner permissions (rwx)
└── File type (- = file, d = directory, l = symlink)
```

### 6. The Permission Model — rwx

> 💡 **Analogy:** Think of permissions like a **security system in an office building**:
> - **Owner** (user) = The person whose name is on the office door — they have the key
> - **Group** = Everyone in that department — they have a department access card
> - **Others** = Visitors from outside — they need to check in at reception

| Permission | On Files | On Directories |
|-----------|----------|----------------|
| `r` (read) | Can view file contents | Can list directory contents (`ls`) |
| `w` (write) | Can modify file contents | Can create/delete files inside |
| `x` (execute) | Can run the file as a program | Can `cd` into the directory |
| `-` (none) | Permission denied | Permission denied |

### 7. Changing Permissions — `chmod`

**Symbolic mode** uses letters and operators:

| Symbol | Meaning |
|--------|---------|
| `u` | User (owner) |
| `g` | Group |
| `o` | Others |
| `a` | All (u+g+o) |
| `+` | Add permission |
| `-` | Remove permission |
| `=` | Set exact permission |

```bash
chmod u+x script.sh       # Give owner execute permission
chmod g-w file.txt         # Remove write from group
chmod o=r file.txt         # Set others to read-only
chmod a+r file.txt         # Give read to everyone
chmod u+rwx,g+rx,o+r file  # Multiple changes at once
```

**Octal (numeric) mode** uses numbers:

| Number | Permission | Binary |
|--------|-----------|--------|
| 0 | `---` (none) | 000 |
| 1 | `--x` (execute) | 001 |
| 2 | `-w-` (write) | 010 |
| 3 | `-wx` (write+execute) | 011 |
| 4 | `r--` (read) | 100 |
| 5 | `r-x` (read+execute) | 101 |
| 6 | `rw-` (read+write) | 110 |
| 7 | `rwx` (all) | 111 |

```bash
chmod 755 script.sh    # rwxr-xr-x  (owner=all, group=read+exec, others=read+exec)
chmod 644 file.txt     # rw-r--r--  (owner=read+write, group=read, others=read)
chmod 700 private/     # rwx------  (owner=all, nobody else)
chmod 600 secret.txt   # rw-------  (owner=read+write only)
```

### 8. Changing Ownership — `chown` and `chgrp`

```bash
# Change owner (requires sudo)
sudo chown priya file.txt          # Change owner to priya
sudo chown priya:engineering file   # Change owner AND group
sudo chown :engineering file        # Change group only (same as chgrp)

# Change group
sudo chgrp engineering file.txt     # Change group to 'engineering'

# Recursive — change for directory and all contents
sudo chown -R rahul:rahul /home/rahul/projects/
```

### 9. Default Permissions — `umask`

The `umask` controls what permissions are **removed** from newly created files and directories.

> 💡 **Analogy:** Think of `umask` as a **filter on a water pipe**. The system starts with full permissions (like full water pressure), and the umask **blocks** certain permissions from flowing through.

```bash
# View current umask
umask           # 0022 (common default)

# How it works:
# Default file permissions:  666 (rw-rw-rw-)
# Minus umask:              -022
# Result:                    644 (rw-r--r--)
#
# Default directory permissions: 777 (rwxrwxrwx)
# Minus umask:                  -022
# Result:                        755 (rwxr-xr-x)

# Set a more restrictive umask
umask 077       # New files: 600 (rw-------), New dirs: 700 (rwx------)
```

### 10. Special Permissions — setuid, setgid, Sticky Bit

These are advanced permissions for special use cases:

| Special Permission | Octal | Symbol | Effect |
|-------------------|-------|--------|--------|
| **setuid** | 4000 | `s` on user's `x` | File runs as the **file owner**, not the user running it |
| **setgid** | 2000 | `s` on group's `x` | File runs as the **file's group**; new files in dir inherit the group |
| **sticky bit** | 1000 | `t` on other's `x` | In a directory, only the file owner can delete their own files |

```bash
# setuid example — passwd command runs as root
ls -l /usr/bin/passwd
# -rwsr-xr-x 1 root root ... /usr/bin/passwd
#    ^ 's' instead of 'x' = setuid is set

# Sticky bit example — /tmp directory
ls -ld /tmp
# drwxrwxrwt ... /tmp
#          ^ 't' = sticky bit (anyone can write, but can only delete own files)

# Set special permissions
chmod 4755 program        # setuid + rwxr-xr-x
chmod 2755 shared_dir     # setgid on directory
chmod 1777 public_dir     # sticky bit on directory
```

---

## 🧠 Key Terminology

| Term | Definition |
|------|-----------|
| **UID** | User ID — unique number identifying each user (root = 0) |
| **GID** | Group ID — unique number identifying each group |
| **root** | The superuser (UID 0) with unlimited privileges |
| **sudo** | "Super User Do" — run a command with root privileges |
| **rwx** | Read, Write, Execute — the three basic permissions |
| **chmod** | Command to change file/directory permissions |
| **chown** | Command to change file/directory ownership |
| **umask** | Mask that controls default permissions for new files |
| **setuid** | Special permission — file executes as its owner |
| **setgid** | Special permission — file executes as its group; dirs inherit group |
| **sticky bit** | Special permission — prevents users from deleting others' files in shared dirs |
| **octal mode** | Numeric way to represent permissions (e.g., 755, 644) |

---

## 💡 Practice Tips

1. **Start with `ls -l` everywhere** — practice reading permission strings until it becomes second nature.
2. **Use symbolic mode first** — `chmod u+x` is easier to understand than `chmod 755` when you're learning.
3. **Create a practice directory** — make a temp folder and experiment with `chmod`, `chown` safely.
4. **Remember the octal shortcut**: 4=read, 2=write, 1=execute. Just add them up! `rwx = 4+2+1 = 7`.
5. **Never use `chmod 777`** — it gives everyone full access. It's like leaving your office unlocked with a "take anything" sign. ❌
6. **Use `stat` for detailed info** — `stat filename` shows permissions in both symbolic and octal format.
7. **Think in terms of "least privilege"** — give only the permissions that are actually needed, nothing more.

---

## 📝 What's Next?

After completing this phase, you should be able to:
- ✅ Identify your user, UID, GID, and groups
- ✅ Read and understand every part of `ls -l` output
- ✅ Change permissions using both symbolic and octal modes
- ✅ Change file ownership with `chown` and `chgrp`
- ✅ Understand and set `umask` values
- ✅ Explain setuid, setgid, and sticky bit

Move on to **Phase 6: Input/Output Redirection & Pipes** when you're comfortable with these concepts!
