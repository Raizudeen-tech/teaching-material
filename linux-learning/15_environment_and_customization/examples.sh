#!/bin/bash
# =============================================================================
# Phase 15: Environment, Aliases & Customization — Examples
# =============================================================================
# This file demonstrates:
#   - Reading and setting environment variables
#   - Creating aliases
#   - Customizing the PS1 prompt
# =============================================================================

# -----------------------------------------------------------------------------
# Example 1: Reading Environment Variables
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 1: Environment Variables"
echo "========================================"
echo "Hello, $USER!"
echo "Your home directory is: $HOME"
echo "Your current shell is: $SHELL"
echo ""

# -----------------------------------------------------------------------------
# Example 2: Setting Variables
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 2: Setting Variables"
echo "========================================"
echo "Setting a temporary variable MY_COURSE..."
export MY_COURSE="Linux Mastery"
echo "The course is: $MY_COURSE"
echo "(This variable will disappear when this script finishes!)"
echo ""

# -----------------------------------------------------------------------------
# Example 3: Understanding $PATH
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 3: The PATH Variable"
echo "========================================"
echo "Your current PATH looks like this:"
echo "$PATH"
echo ""
echo "Notice it is a list of directories separated by colons (:)."
echo "If you type 'ls', Linux searches those directories in order until it finds it."
echo ""

# -----------------------------------------------------------------------------
# Example 4: Creating Aliases
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 4: Aliases (Shortcuts)"
echo "========================================"
echo "Creating an alias 'greet' that prints a message..."
# Note: Aliases don't usually work inside non-interactive bash scripts by default,
# but we can enable them for this example:
shopt -s expand_aliases

alias greet='echo "Namaste! Welcome to Linux."'
echo "Running 'greet':"
greet
echo ""

# -----------------------------------------------------------------------------
# Example 5: PS1 Prompt Customization
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 5: PS1 Prompt"
echo "========================================"
echo "Your current PS1 prompt configuration is:"
echo "$PS1"
echo ""
echo "If you want a simple prompt, you could add this to your .bashrc:"
echo 'export PS1="\u @ \w $ "'
echo "(Which looks like: rahul @ ~/documents $ )"
echo ""

# -----------------------------------------------------------------------------
# Example 6: Shell Functions
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 6: Shell Functions (Better than aliases!)"
echo "========================================"
echo "Aliases can't take arguments easily. Shell functions can!"
echo "Defining a function 'mkcd' to make a directory and enter it..."

mkcd() {
    mkdir -p "$1"
    cd "$1" || exit
    echo "Successfully created and entered: $PWD"
}

echo "Running: mkcd temp_test_dir"
mkcd temp_test_dir
cd ..
rm -rf temp_test_dir
echo ""

# =============================================================================
# 🎉 Congratulations! You've learned how to customize your environment!
# =============================================================================
