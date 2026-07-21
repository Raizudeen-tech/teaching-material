# Phase 2: Navigating the File System

Welcome back! Now that you can open a terminal and run basic commands, it's time to learn how to **move around** inside your Linux system. Think of this phase as learning to walk before you run — once you can navigate the filesystem, everything else becomes easier! 🗂️

---

## 🎯 What You'll Learn

- How the Linux filesystem is organized (the directory hierarchy)
- Important directories and what they contain (`/`, `/home`, `/etc`, `/var`, `/tmp`, etc.)
- How to check where you are (`pwd`)
- How to list files and folders (`ls` with various flags)
- How to move between directories (`cd`)
- Absolute vs relative paths
- Special shortcuts: `.`, `..`, `~`
- Tab completion (your new best friend!)
- Viewing directory structure with `tree`

---

## 📚 Key Concepts

### 1. The Linux Filesystem Hierarchy

In Linux, **everything is organized in a single tree structure** starting from the **root directory** `/`. Unlike Windows (which has `C:\`, `D:\`, etc.), Linux has just one tree — and everything hangs from the root.

> 💡 **Analogy:** Think of the Linux filesystem as a giant **filing cabinet**. The root `/` is the entire cabinet. Each **drawer** is a top-level directory (like `/home`, `/etc`, `/var`). Inside each drawer, there are **folders within folders** — you can go as deep as you need!

```
/                       ← Root (the top of everything)
├── home/               ← User home directories
│   ├── rahul/          ← Rahul's personal files
│   └── priya/          ← Priya's personal files
├── etc/                ← System configuration files
├── var/                ← Variable data (logs, caches)
├── tmp/                ← Temporary files
├── usr/                ← User programs and utilities
├── bin/                ← Essential command binaries
├── sbin/               ← System administration binaries
├── opt/                ← Optional/third-party software
├── dev/                ← Device files
├── proc/               ← Process information (virtual)
├── boot/               ← Boot loader files
└── root/               ← Home directory of the root user
```

### 2. Important Directories Explained

| Directory | Purpose | Analogy |
|-----------|---------|---------|
| `/` | Root — the top of the filesystem | The main building entrance |
| `/home` | Personal directories for each user | Individual apartments in a building |
| `/home/rahul` | Rahul's personal files, settings, desktop | Rahul's apartment |
| `/etc` | System configuration files | The building's blueprint room |
| `/var` | Variable data — logs, mail, databases | The building's maintenance records |
| `/tmp` | Temporary files (cleared on reboot) | A scratch pad — write and discard |
| `/usr` | User programs, libraries, documentation | The building's shared library |
| `/bin` | Essential commands (`ls`, `cp`, `cat`) | The toolbox everyone can use |
| `/sbin` | System admin commands (`fdisk`, `reboot`) | The admin-only toolbox |
| `/opt` | Optional/third-party software | Guest rooms for visiting software |
| `/dev` | Device files (disks, keyboards, etc.) | Electrical outlets and connections |
| `/proc` | Virtual filesystem for process info | A live dashboard of what's running |
| `/boot` | Boot loader and kernel files | The building's power switch room |

> 💡 **Remember:** In Linux, the `/home/rahul` directory is often written as `~` (tilde). So `~/Documents` means `/home/rahul/Documents` if you're logged in as rahul.

### 3. pwd — Where Am I?

**`pwd`** stands for **P**rint **W**orking **D**irectory. It tells you your current location in the filesystem.

```bash
$ pwd
/home/rahul

$ cd /etc
$ pwd
/etc

$ cd ~
$ pwd
/home/rahul
```

> 💡 **Analogy:** `pwd` is like checking Google Maps to see where you are right now. No matter how lost you feel, `pwd` always tells you your exact location!

### 4. ls — What's Here?

**`ls`** **l**i**s**ts the contents of a directory. It's probably the command you'll use most often!

#### Basic usage:

```bash
ls              # List files in current directory
ls /home        # List files in /home directory
ls Documents    # List files in Documents subdirectory
```

#### Essential flags:

| Flag | Purpose | Example |
|------|---------|---------|
| `-l` | Long format (permissions, size, date) | `ls -l` |
| `-a` | Show **all** files, including hidden (dotfiles) | `ls -a` |
| `-h` | **Human-readable** sizes (KB, MB, GB) | `ls -lh` |
| `-R` | **Recursive** — list subdirectories too | `ls -R` |
| `-t` | Sort by **time** (newest first) | `ls -lt` |
| `-S` | Sort by **size** (largest first) | `ls -lS` |
| `-r` | **Reverse** the sort order | `ls -ltr` |

#### Understanding `ls -l` output:

```
-rw-r--r-- 1 rahul rahul 4096 Jul 18 14:30 notes.txt
│          │ │     │     │    │             │
│          │ │     │     │    │             └── filename
│          │ │     │     │    └──────────────── last modified date
│          │ │     │     └───────────────────── file size (bytes)
│          │ │     └─────────────────────────── group owner
│          │ └───────────────────────────────── file owner
│          └─────────────────────────────────── number of hard links
└────────────────────────────────────────────── file permissions
```

> ⚠️ **Hidden files** in Linux start with a dot (`.`). For example, `.bashrc` and `.profile` are hidden configuration files. You need `ls -a` to see them!

### 5. cd — Moving Around

**`cd`** stands for **C**hange **D**irectory. It's how you move from one directory to another.

```bash
cd /home/rahul/Documents    # Go to an absolute path
cd Documents                # Go to Documents (relative to current location)
cd ..                       # Go up one level (to parent directory)
cd ../..                    # Go up two levels
cd ~                        # Go to your home directory
cd                          # Also goes to your home directory!
cd -                        # Go back to the PREVIOUS directory
```

### 6. Absolute vs Relative Paths

This is a crucial concept — it determines how you "address" files and directories.

**Absolute path** — starts from root `/`, gives the full location:
```bash
cd /home/rahul/Documents/projects
#  ^ starts from root — works from anywhere
```

**Relative path** — starts from where you currently are:
```bash
cd Documents/projects
#  ^ starts from current directory — depends on where you are
```

> 💡 **Analogy:** Think of giving directions to your friend Priya.
> - **Absolute path:** "Go to 42 MG Road, Bengaluru, Karnataka, India" — works no matter where Priya is standing.
> - **Relative path:** "Go two streets forward, then turn left" — only works if Priya is at a specific starting point!

| Feature | Absolute Path | Relative Path |
|---------|--------------|---------------|
| Starts with | `/` (root) | Directory name, `.`, or `..` |
| Works from anywhere? | ✅ Yes | ❌ Only from the right location |
| Example | `/home/rahul/file.txt` | `Documents/file.txt` |
| When to use | Scripts, configs | Quick navigation |

### 7. Special Directory Shortcuts

| Shortcut | Meaning | Example |
|----------|---------|---------|
| `.` | Current directory | `./script.sh` (run script in current dir) |
| `..` | Parent directory (one level up) | `cd ..` |
| `~` | Home directory | `cd ~/Documents` |
| `-` | Previous directory | `cd -` (go back to where you were) |

```bash
$ pwd
/home/rahul/Documents/projects

$ cd ..          # Go up to /home/rahul/Documents
$ cd ../..       # Go up two levels to /home/rahul
$ cd ~           # Go to home directory
$ cd -           # Go back to the previous directory
```

### 8. Tab Completion — Your New Best Friend!

**Tab completion** is one of the most useful features of the terminal. Start typing a filename or command, then press `Tab`:

- **Single match:** Bash completes the name automatically
- **Multiple matches:** Press `Tab` twice to see all options

```bash
$ cd Doc<Tab>         # Completes to: cd Documents/
$ ls /etc/pass<Tab>   # Completes to: ls /etc/passwd
$ cd D<Tab><Tab>      # Shows: Desktop/  Documents/  Downloads/
```

> 💡 **Pro Tip:** Tab completion isn't just for saving keystrokes — it also **prevents typos**! If Tab doesn't complete, it means the file/directory doesn't exist (or you have a typo in what you've typed so far).

### 9. The tree Command

**`tree`** shows a visual, tree-like representation of a directory structure. It's incredibly helpful for understanding how files are organized.

```bash
$ tree
.
├── Documents
│   ├── notes.txt
│   └── projects
│       ├── app.py
│       └── README.md
├── Downloads
│   └── file.zip
└── Pictures
    └── photo.jpg

4 directories, 5 files
```

Useful options:

```bash
tree -L 2       # Limit depth to 2 levels
tree -d         # Show only directories (no files)
tree -a         # Show hidden files too
tree -h         # Show file sizes in human-readable format
```

> ⚠️ **Note:** `tree` might not be installed by default. Install it with:
> ```bash
> sudo apt install tree      # Ubuntu/Debian
> sudo dnf install tree      # Fedora
> ```

---

## 🧠 Key Terminology

| Term | Definition |
|------|-----------|
| Filesystem | The way files and directories are organized on disk |
| Root (`/`) | The top-level directory — the starting point of the entire filesystem |
| Home Directory | Your personal directory (`/home/username`) — where your files live |
| Working Directory | The directory you're currently in (shown by `pwd`) |
| Absolute Path | A full path starting from root `/` (e.g., `/home/rahul/file.txt`) |
| Relative Path | A path relative to your current location (e.g., `Documents/file.txt`) |
| Parent Directory | The directory one level above the current one (accessed with `..`) |
| Hidden Files | Files starting with `.` — not shown by default in `ls` |
| Dotfile | A hidden configuration file (e.g., `.bashrc`, `.profile`) |
| Tab Completion | Pressing Tab to auto-complete file/directory names |

---

## 💡 Practice Tips

1. **Use `pwd` frequently** when you're learning. It's your compass — always know where you are before running commands.
2. **Explore your system!** Try `ls /etc`, `ls /var/log`, `ls /usr/bin` to see what's in different directories. You won't break anything by just looking!
3. **Master tab completion early.** It will save you thousands of keystrokes and prevent countless typos.
4. **Use `cd -` to jump back.** If you go to `/etc` and want to go back, just type `cd -`.
5. **Combine `ls` flags:** `ls -lah` is a favourite combo — long format, all files, human-readable sizes.
6. **Install and use `tree`** for a visual overview of directories. It's especially helpful when exploring unfamiliar project structures.

---

## 📝 What's Next?

After completing this phase, you should be able to:
- ✅ Explain the Linux filesystem hierarchy
- ✅ Know the purpose of key directories (`/home`, `/etc`, `/var`, `/tmp`, `/usr`, `/bin`)
- ✅ Use `pwd` to find your current location
- ✅ Use `ls` with flags (`-l`, `-a`, `-h`, `-R`, `-t`) to explore directories
- ✅ Navigate using `cd` with absolute and relative paths
- ✅ Use shortcuts: `.`, `..`, `~`, `-`
- ✅ Use tab completion to auto-complete paths
- ✅ Use `tree` to visualize directory structures

Move on to **Phase 3: Working with Files & Directories** when you're comfortable with these concepts!
