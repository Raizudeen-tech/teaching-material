# Phase 15: Environment, Aliases & Customization

Linux is incredibly customizable. If you don't like how something works, you can almost always change it. In this phase, we'll learn how to customize your shell environment, create shortcuts for long commands, and make your terminal look and feel exactly how you want.

---

## 🎯 What You'll Learn

- Understanding and modifying Environment Variables
- How the `$PATH` variable works (and why commands sometimes say "not found")
- Customizing your terminal's startup routine (`.bashrc`)
- Creating your own command shortcuts (aliases)
- Customizing the look of your terminal prompt (`PS1`)
- Controlling how your command history is saved

---

## 📚 Key Concepts

### 1. Environment Variables

Your shell (Bash) keeps a list of variables in memory that define your current "environment." These variables tell programs who you are, where your home is, and what language you speak.

> 💡 **Analogy:** Environment variables are like your personal ID card and preferences profile that you carry with you. Every program you open can look at this profile to know how to behave.

```bash
# Print a specific environment variable
echo $USER
echo $HOME
echo $SHELL

# See ALL environment variables currently set
printenv

# Create a NEW environment variable for the current session
export MY_VAR="Hello World"
echo $MY_VAR
```

### 2. The Mighty `$PATH`

When you type `ls`, how does Linux know where the `ls` program is? It looks through a list of directories stored in the `$PATH` variable.

```bash
# View your current PATH
echo $PATH
# Output looks like: /usr/local/bin:/usr/bin:/bin:/usr/local/games:/usr/games

# Add a new folder to your PATH (e.g., a folder of your own scripts)
export PATH="$PATH:/home/rahul/my_scripts"
```
*(If a program is not in one of the folders listed in `$PATH`, you have to type its full location, like `/home/rahul/my_scripts/my_program.sh`, to run it).*

### 3. The Morning Routine (`.bashrc`)

When you open a new terminal window, Bash runs a hidden script in your home directory called `.bashrc` before giving you the prompt. 

> 💡 **Analogy:** `.bashrc` is your morning routine. Every time you wake up (open a terminal), you follow the routine: brush teeth, make coffee (set variables, load aliases) before you are ready to work.

If you want a variable or setting to be permanent, you must add it to your `~/.bashrc` file.

```bash
# Apply changes made to .bashrc immediately without restarting the terminal
source ~/.bashrc
```
*(Note: `.bash_profile` or `.profile` is run only when you completely log in to the system, while `.bashrc` is run every time you open a terminal window).*

### 4. Command Shortcuts (Aliases)

Tired of typing long, complicated commands? Create an alias!

```bash
# Create a temporary alias
alias ll='ls -alF'
alias update='sudo apt update && sudo apt upgrade'

# Remove an alias
unalias update
```
To make these permanent, add them to your `~/.bashrc` (or `~/.bash_aliases` if your `.bashrc` is configured to load it).

### 5. Customizing the Prompt (`PS1`)

The text that appears before you type a command (e.g., `rahul@ubuntu:~$ `) is controlled by the `PS1` environment variable.

```bash
# A very basic prompt
export PS1="\u@\h:\w\$ "

# \u = Username (rahul)
# \h = Hostname (ubuntu)
# \w = Working directory (~)
# \$ = Shows '$' for normal users, '#' for root
```
You can add ANSI color codes to make it look amazing, though the syntax gets a bit messy!

### 6. Command History Configuration

By default, Bash saves the commands you type in `~/.bash_history` so you can press the UP arrow to find them again. You can customize how this works in your `.bashrc`.

```bash
# Number of commands to remember in the current session
export HISTSIZE=1000

# Number of commands to save to the file
export HISTFILESIZE=2000

# Ignore duplicate commands and commands starting with a space
export HISTCONTROL=ignoreboth
```

---

## 🧠 Key Terminology

| Term | Definition |
|------|-----------|
| **Environment Variable** | A dynamic value that can affect the way running processes behave on a computer. |
| **`$PATH`** | The variable specifying the directories where executable programs are located. |
| **Alias** | A custom shortcut for a command or string of commands. |
| **`source`** | A command that reads and executes commands from a file in the current shell. |

---

## 💡 Practice Tips

1. **Back up your `.bashrc`:** Before editing your `.bashrc` for the first time, make a backup! `cp ~/.bashrc ~/.bashrc.backup`. If you break something, you can easily restore it.
2. **Use comments in `.bashrc`:** When you add custom aliases or variables to your `.bashrc`, put a comment `# My Custom Stuff` above them so you remember what you changed.
3. **Hide secrets with spaces:** If `HISTCONTROL=ignoreboth` is set, you can type a space before a command (e.g., ` mysql -u root -pPassword`) and it won't be saved in your history file!

---

## 📝 What's Next?

After completing this phase, you should be able to:
- ✅ View and set environment variables
- ✅ Understand how the `$PATH` variable works
- ✅ Create useful aliases for long commands
- ✅ Customize your terminal prompt
- ✅ Make your customizations permanent using `.bashrc`

Move on to **Phase 16: Real-World Projects & Automation** to put everything you've learned into practice!
