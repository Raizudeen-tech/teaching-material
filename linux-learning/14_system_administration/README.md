# Phase 14: System Administration Essentials

Welcome to Phase 14! 🎉 You've been learning to use Linux — now it's time to learn how
to **manage** it. System administration is what separates a casual user from someone who
can keep a Linux system running smoothly. Whether you're managing your own laptop in
Mumbai or a fleet of servers in Hyderabad, these skills are essential.

---

## 🎯 What You'll Learn

- Manage system services using **systemctl**
- Understand services, daemons, and how Linux starts them
- Read and analyze system logs with **journalctl**
- Explore important log files in `/var/log/`
- Schedule recurring tasks with **cron** and one-time tasks with **at**
- Shut down, reboot, and manage system power
- Check system information (uptime, memory, CPU, hardware)
- Understand runlevels and systemd targets

---

## 📚 Key Concepts

### 1. Services and Daemons

A **service** is a program that runs in the background, performing tasks without user
interaction. A **daemon** is the technical name for such a background process (usually
ending in 'd', like `sshd`, `httpd`, `cron`).

> 💡 **Analogy:** Think of services as **employees in an office building**. The security
> guard (sshd) is always at the door checking credentials. The mail clerk (postfix) handles
> emails. The janitor (cron) runs cleanup tasks on a schedule. They all work silently in
> the background — you don't see them, but they keep everything running!

### 2. systemctl — The Control Panel for Services

**systemctl** is the main command for managing services on modern Linux systems (using systemd).

> 💡 **Analogy:** `systemctl` is like the **control panel** or **switch board** in an office
> building. Want to turn on the AC? Flip a switch. Want to stop the music? Flip another
> switch. Each service has its own switch that you can start, stop, or set to auto-start.

#### Starting and Stopping Services
```bash
# Start a service
sudo systemctl start nginx

# Stop a service
sudo systemctl stop nginx

# Restart a service (stop + start)
sudo systemctl restart nginx

# Reload configuration without restarting
sudo systemctl reload nginx
```

#### Checking Service Status
```bash
# Check if a service is running
systemctl status nginx

# Quick checks (just prints one word)
systemctl is-active nginx     # "active" or "inactive"
systemctl is-enabled nginx    # "enabled" or "disabled"
systemctl is-failed nginx     # "failed" or "active"
```

#### Enabling/Disabling Services at Boot
```bash
# Enable a service to start automatically at boot
sudo systemctl enable nginx

# Disable a service from starting at boot
sudo systemctl disable nginx

# Enable AND start immediately
sudo systemctl enable --now nginx
```

#### Listing Services
```bash
# List all active services
systemctl list-units --type=service

# List all services (including inactive)
systemctl list-units --type=service --all

# List enabled services
systemctl list-unit-files --type=service --state=enabled

# List failed services
systemctl --failed
```

### 3. journalctl — Reading System Logs

**journalctl** is the tool for reading logs from the **systemd journal**. It's the
centralized logging system for modern Linux.

```bash
# View all journal logs (most recent at bottom)
journalctl

# View logs for a specific service
journalctl -u nginx

# Follow logs in real-time (like tail -f)
journalctl -f

# Follow logs for a specific service
journalctl -u nginx -f

# View logs since a specific time
journalctl --since "2024-01-15 10:00:00"
journalctl --since "1 hour ago"
journalctl --since today

# View logs between two times
journalctl --since "2024-01-15" --until "2024-01-16"

# Show only the last N lines
journalctl -n 50

# Show only error messages
journalctl -p err

# Show kernel messages
journalctl -k
```

Priority levels for `-p` flag:

| Level | Name | Description |
|-------|------|-------------|
| 0 | `emerg` | System is unusable |
| 1 | `alert` | Immediate action needed |
| 2 | `crit` | Critical errors |
| 3 | `err` | Errors |
| 4 | `warning` | Warnings |
| 5 | `notice` | Normal but significant |
| 6 | `info` | Informational |
| 7 | `debug` | Debug messages |

### 4. Important Log Files in /var/log/

While `journalctl` is the modern way, traditional log files still exist:

| Log File | What It Contains |
|----------|-----------------|
| `/var/log/syslog` | General system messages (Debian/Ubuntu) |
| `/var/log/auth.log` | Authentication events (logins, sudo usage) |
| `/var/log/kern.log` | Kernel messages (hardware, drivers) |
| `/var/log/dpkg.log` | Package installation/removal history |
| `/var/log/boot.log` | Boot process messages |
| `/var/log/dmesg` | Kernel ring buffer (hardware detection) |
| `/var/log/apt/` | APT package manager logs |

```bash
# View the last 20 lines of syslog
sudo tail -20 /var/log/syslog

# Watch auth.log for login attempts in real-time
sudo tail -f /var/log/auth.log

# Search for errors in kern.log
sudo grep -i "error" /var/log/kern.log
```

### 5. Cron Jobs — Scheduled Tasks

**Cron** is a time-based task scheduler. It runs commands automatically at specified
times and intervals.

> 💡 **Analogy:** Cron is like an **alarm clock that runs tasks automatically**. Just like
> you set an alarm to wake up at 6 AM every day, cron lets you schedule a backup at 2 AM
> every night, or a cleanup script every Sunday. Once set, it works without you!

#### Cron Syntax (5 Fields)
```
┌───────────── minute (0-59)
│ ┌───────────── hour (0-23)
│ │ ┌───────────── day of month (1-31)
│ │ │ ┌───────────── month (1-12)
│ │ │ │ ┌───────────── day of week (0-7, 0 and 7 = Sunday)
│ │ │ │ │
* * * * * command_to_run
```

#### Common Cron Examples
```bash
# Run every minute
* * * * * /path/to/script.sh

# Run at 2:30 AM every day
30 2 * * * /home/rahul/backup.sh

# Run every Monday at 9 AM
0 9 * * 1 /home/priya/weekly-report.sh

# Run on the 1st of every month at midnight
0 0 1 * * /home/rahul/monthly-cleanup.sh

# Run every 15 minutes
*/15 * * * * /home/priya/check-server.sh

# Run at 6 PM on weekdays (Mon-Fri)
0 18 * * 1-5 /home/rahul/end-of-day.sh

# Run every 6 hours
0 */6 * * * /home/priya/sync-data.sh
```

#### Managing Cron Jobs
```bash
# Edit your crontab (opens in default editor)
crontab -e

# List your current cron jobs
crontab -l

# Remove all your cron jobs
crontab -r

# Edit crontab for a specific user (as root)
sudo crontab -u priya -e
```

> ⚠️ **Tip:** Use [crontab.guru](https://crontab.guru) to verify your cron expressions!
> It's an excellent online tool that explains cron syntax in plain English.

### 6. The at Command — One-Time Scheduled Tasks

While cron is for recurring tasks, **at** schedules a command to run **once** at a
specific time.

```bash
# Run a command at a specific time
at 10:30 PM
> /home/rahul/send-report.sh
> <Ctrl+D>

# Run a command 2 hours from now
at now + 2 hours
> echo "Reminder: Meeting with Priya" | mail -s "Reminder" rahul@example.com
> <Ctrl+D>

# Run tomorrow at 9 AM
at 9:00 AM tomorrow
> /home/rahul/morning-tasks.sh
> <Ctrl+D>

# List pending at jobs
atq

# Remove an at job (by job number)
atrm 5
```

### 7. System Power Management

```bash
# Shut down immediately
sudo shutdown now

# Shut down in 10 minutes with a message
sudo shutdown +10 "System going down for maintenance - Rahul"

# Shut down at a specific time
sudo shutdown 22:00

# Cancel a scheduled shutdown
sudo shutdown -c

# Reboot the system
sudo reboot

# Power off (alternative)
sudo poweroff

# Halt the system (stops but may not power off)
sudo halt
```

### 8. Runlevels and Systemd Targets

**Runlevels** (old SysVinit) and **targets** (modern systemd) define the system's
operational state.

| Runlevel | Systemd Target | Description |
|----------|---------------|-------------|
| 0 | `poweroff.target` | Shut down the system |
| 1 | `rescue.target` | Single-user mode (recovery) |
| 2 | `multi-user.target` | Multi-user, no GUI (Debian) |
| 3 | `multi-user.target` | Multi-user, no GUI |
| 5 | `graphical.target` | Multi-user with GUI |
| 6 | `reboot.target` | Reboot the system |

```bash
# Check current target
systemctl get-default

# Set default target to text mode (no GUI)
sudo systemctl set-default multi-user.target

# Set default target to GUI mode
sudo systemctl set-default graphical.target

# Switch to a different target immediately
sudo systemctl isolate multi-user.target
```

### 9. System Information Commands

```bash
# How long has the system been running?
uptime

# Memory usage
free -h          # Human-readable format
free -m          # In megabytes

# CPU information
lscpu

# USB devices
lsusb

# PCI devices (network cards, graphics, etc.)
lspci

# Block devices (disks and partitions)
lsblk

# System hostname
hostname
hostnamectl
```

---

## 🧠 Key Terminology

| Term | Definition |
|------|-----------|
| **Service** | A program running in the background performing specific tasks |
| **Daemon** | Technical name for a background service process |
| **systemctl** | Command to manage systemd services |
| **systemd** | The init system and service manager used by most modern Linux distros |
| **journalctl** | Tool to read logs from the systemd journal |
| **Cron** | Time-based task scheduler for recurring jobs |
| **Crontab** | A file containing the user's cron job schedule |
| **at** | Tool for scheduling one-time tasks |
| **Runlevel** | System operational state (SysVinit terminology) |
| **Target** | Systemd equivalent of runlevels |
| **uptime** | Shows how long the system has been running |

---

## 💡 Practice Tips

1. **Start with `systemctl status`** — It's the safest way to explore services without changing anything.
2. **Always check status after start/stop** — Verify your changes took effect.
3. **Use `journalctl -f` while debugging** — Real-time log watching is incredibly useful.
4. **Test cron jobs with simple commands first** — Use `echo "test" >> /tmp/crontest.log` before complex scripts.
5. **Remember the cron field order** — "Minute, Hour, Day, Month, Weekday" — memorize it!
6. **Be careful with `shutdown`** — Always double-check you're on the right machine, especially on remote servers!
7. **Use `free -h` regularly** — Monitor memory usage to catch problems early.
8. **Read logs when things go wrong** — `/var/log/syslog` and `journalctl` are your best debugging friends.

---

## 📝 What's Next?

After completing this phase, you should be able to:
- ✅ Start, stop, and manage services with systemctl
- ✅ Read and filter system logs with journalctl
- ✅ Schedule recurring tasks using cron
- ✅ Check system information (memory, CPU, uptime)
- ✅ Understand system targets and power management

Move on to **Phase 15: Environment, Aliases & Customization** when you're comfortable with these concepts!
