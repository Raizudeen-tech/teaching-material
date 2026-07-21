#!/bin/bash
# =============================================================================
# Phase 6: Input/Output Redirection & Pipes — Examples
# =============================================================================
# This file demonstrates:
#   - Redirecting output (> and >>)
#   - Redirecting errors (2>)
#   - Piping commands (|)
#   - Command chaining (&&, ||, ;)
# =============================================================================

PLAYGROUND="phase6_playground"
mkdir -p "$PLAYGROUND"
cd "$PLAYGROUND" || exit

# -----------------------------------------------------------------------------
# Example 1: Output Redirection (>)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 1: Overwriting Output (>)"
echo "========================================"
echo "Sending text into a file instead of the screen..."
echo "Hello, Linux!" > message.txt
cat message.txt

echo "Overwriting the same file..."
echo "Goodbye, Windows!" > message.txt
cat message.txt
echo ""

# -----------------------------------------------------------------------------
# Example 2: Appending Output (>>)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 2: Appending Output (>>)"
echo "========================================"
echo "Adding to the end of the file instead of overwriting..."
echo "Just kidding, I use both." >> message.txt
echo "One more line." >> message.txt
cat message.txt
echo ""

# -----------------------------------------------------------------------------
# Example 3: Error Redirection (2>)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 3: Redirecting Errors (2>)"
echo "========================================"
echo "Trying to read a file that doesn't exist..."
# Normally this prints an error to the screen. 
# We'll send the error to a file instead.
cat fake_file.txt 2> error_log.txt
echo "What's in the error log?"
cat error_log.txt
echo ""

# -----------------------------------------------------------------------------
# Example 4: The Black Hole (/dev/null)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 4: /dev/null"
echo "========================================"
echo "Sending an error to the void so we never see it..."
cat fake_file.txt 2> /dev/null
echo "(Nothing printed! The error vanished.)"
echo ""

# -----------------------------------------------------------------------------
# Example 5: Basic Pipes (|)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 5: Pipes (|)"
echo "========================================"
echo "Creating a list of fruits..."
echo -e "apple\nbanana\ncherry\ndate\nelderberry" > fruits.txt

echo "Piping 'cat' into 'wc -l' to count lines:"
cat fruits.txt | wc -l

echo "Piping 'cat' into 'grep' to find 'apple':"
cat fruits.txt | grep "apple"
echo ""

# -----------------------------------------------------------------------------
# Example 6: Multiple Pipes (Assembly Line)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 6: The Assembly Line"
echo "========================================"
echo -e "dog\ncat\ndog\nbird\ncat\ndog" > pets.txt

echo "Finding unique pets, sorted alphabetically:"
# Step 1: Read the file
# Step 2: Sort it alphabetically
# Step 3: Remove adjacent duplicates
cat pets.txt | sort | uniq
echo ""

# -----------------------------------------------------------------------------
# Example 7: Splitting Output (tee)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 7: Using tee"
echo "========================================"
echo "Printing to the screen AND saving to a file simultaneously:"
echo "This is a tee test." | tee tee_output.txt
echo "Checking the file:"
cat tee_output.txt
echo ""

# -----------------------------------------------------------------------------
# Example 8: Command Chaining (&&, ||, ;)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 8: Command Chaining"
echo "========================================"
echo "Using ';' (Run sequentially regardless of success):"
echo "First" ; echo "Second"

echo "Using '&&' (AND - Run second ONLY if first succeeds):"
echo "First works" && echo "Second runs!"
ls /fake/dir 2>/dev/null && echo "This will NOT run."

echo "Using '||' (OR - Run second ONLY if first fails):"
ls /fake/dir 2>/dev/null || echo "First failed, so I am running!"
echo ""

# Cleanup
cd ..
rm -rf "$PLAYGROUND"

# =============================================================================
# 🎉 Congratulations! You've mastered data flow in Linux!
# =============================================================================
