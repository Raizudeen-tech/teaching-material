# Phase 16: Real-World Projects & Automation

Welcome to the final phase! You have learned the alphabet, you have learned the grammar, and now it's time to write the novel. In this phase, there are no new commands to learn. Instead, you will combine everything you know to build real, practical automation scripts that system administrators use every day.

---

## 🎯 The Capstone Projects

This phase consists of **5 Real-World Projects**. 

We have provided the complete solution for Project 1 in `examples.sh` to show you how a professional script is structured. Your job is to complete Projects 2-5 in `exercises.sh`.

### 🖥️ Project 1: System Health Monitor (Reference Project)

**Goal:** Create a script that acts as a dashboard for your server's health.
**Requirements:**
- Display the current date and time
- Show system uptime
- Show current memory (RAM) usage
- Show disk space usage (specifically the root `/` partition)
- Display the top 3 processes consuming the most CPU
- Save all of this into a file called `health_report.txt`

*(See `examples.sh` for the complete code of this project!)*

---

### 💾 Project 2: Automated Backup Script

**Goal:** Create a script that safely backs up an important directory.
**Requirements:**
- The script should accept two arguments: the directory to backup, and the destination directory.
- Verify that the source directory actually exists before proceeding.
- Create a compressed tarball (e.g., `.tar.gz`) of the source.
- The name of the backup file should include the current date (e.g., `backup_2026-07-15.tar.gz`).
- Print a success message with the final size of the backup file.

---

### 📊 Project 3: Log Analyzer

**Goal:** Parse a log file to extract useful security information.
**Requirements:**
- We provide a dummy log file named `auth.log` containing login attempts.
- Write a script that counts how many times the word "Failed" appears in the log.
- Extract all the IP addresses associated with "Failed" attempts.
- Sort the IP addresses and show how many times each IP failed (using `sort` and `uniq -c`).

---

### 👤 Project 4: User Management Menu

**Goal:** Create an interactive, menu-driven script for managing users.
**Requirements:**
- Use a `while` loop to display a menu continuously until the user chooses to exit.
- Option 1: Add a new user (simulate this with an `echo` statement, don't actually run `useradd`).
- Option 2: Delete a user (simulate with `echo`).
- Option 3: List all current users on the system (read from `/etc/passwd` and use `cut` to show just the usernames).
- Option 4: Exit the script.
- Handle invalid input gracefully.

---

### 🌐 Project 5: Server Health Checker

**Goal:** Check if multiple remote servers are online and responding.
**Requirements:**
- Create an array (or read from a file) containing a list of websites/IPs (e.g., `google.com`, `8.8.8.8`, `fake-offline-server.com`).
- Use a `for` loop to ping each server exactly once.
- If the ping succeeds (exit code 0), print "[ONLINE] Server Name".
- If the ping fails, print "[OFFLINE] Server Name" AND append the offline server's name to a file called `offline_servers.log`.

---

## 💡 Best Practices for Shell Scripting

As you build these projects, keep these professional practices in mind:

1. **Always use comments:** Explain *why* you are doing something, not just *what* you are doing.
2. **Check your variables:** If your script relies on a variable (like a folder path), use an `if` statement to check if it exists before doing something destructive like `rm`.
3. **Use clear variable names:** `$BACKUP_DIR` is infinitely better than `$d`.
4. **Test safely:** Use `echo` to print dangerous commands (like `rm` or `kill`) to the screen instead of actually running them while you are testing.

---

## 📝 What's Next?

After completing these 5 projects, you are no longer a Linux beginner. You are a capable Linux user and scripter.

**Congratulations on completing the Linux Learning Course! 🎉🐧**
