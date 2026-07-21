# Phase 8: Process Management

Every time you run a command or open an application in Linux, it becomes a "process." In this phase, we'll learn how to view, manage, and stop these processes.

---

## 🎯 What You'll Learn

- What processes are and how they are identified
- Viewing running processes using `ps`, `top`, and `htop`
- Running processes in the background so you can keep using your terminal
- Pausing, resuming, and bringing processes to the foreground
- Stopping misbehaving programs using `kill` and signals
- Changing the priority of processes

---

## 📚 Key Concepts

### 1. What is a Process?

A process is a program in execution. When you type `ls`, a process is created, does its job, and then terminates. A web server like Apache runs as a continuous process in the background.

> 💡 **Analogy:** Think of a computer as a company.
> - **Programs** on the hard drive are the job descriptions.
> - **Processes** are the actual workers doing the jobs.
> - Every worker gets an **Employee ID badge** (PID - Process ID).

### 2. Viewing Processes (`ps`, `top`)

How do we see what workers are currently doing their jobs?

```bash
# Snapshot of processes running in the current terminal
ps

# See EVERY process running on the system (System V style)
ps -ef

# See EVERY process (BSD style - very common)
ps aux

# Find the PID of a specific process by name
pgrep sshd
```

While `ps` gives you a static snapshot, `top` gives you a live, updating view (like Task Manager).

```bash
# Open the live process viewer (press 'q' to quit)
top
```
*(Note: `htop` is a much prettier, colorized version of `top`, but it usually needs to be installed first via `sudo apt install htop`).*

### 3. Foreground vs. Background

When you run a command, it normally runs in the **foreground**, locking up your terminal until it finishes. You can run things in the **background** instead!

> 💡 **Analogy:** The foreground is a worker demanding you stand and watch them work. The background is telling the worker to go do it in the corner while you get back to your own tasks.

```bash
# Run a sleep command for 60 seconds (locks terminal)
sleep 60

# Run a sleep command in the BACKGROUND by adding an ampersand (&)
sleep 60 &

# List all background jobs in the current terminal
jobs

# Bring job number 1 to the foreground
fg %1
```

**The Ctrl+Z Trick:**
If you accidentally start a long command in the foreground and want it in the background:
1. Press `Ctrl+Z` to PAUSE the process.
2. Type `bg` and press Enter to resume it in the BACKGROUND.

### 4. Stopping Processes (`kill`, `killall`)

Sometimes workers go crazy and refuse to stop working. We have to send them a signal to stop.

> 💡 **Analogy:** 
> - `SIGTERM` (15) is asking the worker politely: "Please pack up your desk and leave." (They can finish saving their work).
> - `SIGKILL` (9) is calling security: "Throw them out the window right now!" (Work might be lost).

```bash
# Ask process with PID 1234 to stop (sends SIGTERM politely)
kill 1234

# FORCE process with PID 1234 to stop immediately (sends SIGKILL)
kill -9 1234

# Kill ALL processes with a specific name
killall firefox

# Kill processes matching a pattern
pkill python
```

### 5. Keeping Processes Alive (`nohup`)

Normally, if you start a background process and then close your terminal, the process dies. `nohup` (No Hangup) prevents this.

```bash
# Run a script that survives terminal closure
nohup ./long_script.sh &
```
*(Output automatically goes to a file called `nohup.out`).*

### 6. Process Priority (`nice`)

Linux gives CPU time to processes based on priority. You can be "nice" and give your process a lower priority so it doesn't hog the CPU.

```bash
# Run a heavy backup script with a low priority (niceness of 10)
nice -n 10 ./heavy_backup.sh
```
*(Values range from -20 (highest priority, requires sudo) to 19 (lowest priority)).*

---

## 🧠 Key Terminology

| Term | Definition |
|------|-----------|
| **PID** | Process ID — a unique number assigned to every running process. |
| **Daemon** | A background process that runs continuously (usually ends with 'd', like `sshd`). |
| **Signal** | A software interrupt delivered to a process (e.g., telling it to stop). |
| **Job** | A process managed specifically by your current shell/terminal. |

---

## 💡 Practice Tips

1. **Don't use `kill -9` immediately:** Always try a normal `kill <PID>` first. Give the program a chance to save its data and close files cleanly. Only use `-9` if it absolutely refuses to die.
2. **Use `grep` with `ps`:** To find a specific process, you will often do this: `ps aux | grep firefox`. (Though `pgrep firefox` is cleaner!)
3. **Master `Ctrl+C` vs `Ctrl+Z`:** 
   - `Ctrl+C` = Kill the foreground process.
   - `Ctrl+Z` = Pause the foreground process (so you can use `bg` or `fg`).

---

## 📝 What's Next?

After completing this phase, you should be able to:
- ✅ View running processes with `ps` and `top`
- ✅ Run commands in the background with `&`
- ✅ Move processes between background and foreground
- ✅ Send signals to terminate misbehaving processes safely
- ✅ Ensure scripts keep running after you log out

Move on to **Phase 9: Shell Scripting Basics** when you're comfortable with these concepts!
