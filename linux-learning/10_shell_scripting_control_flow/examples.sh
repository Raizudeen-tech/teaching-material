#!/bin/bash
# =============================================================================
# Phase 10: Shell Scripting — Control Flow — Examples
# =============================================================================
# This file demonstrates:
#   - if/elif/else conditions
#   - Numeric and string comparisons
#   - Loops (for, while)
#   - Functions and arrays
# =============================================================================

# -----------------------------------------------------------------------------
# Example 1: Basic If Statement
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 1: Basic If/Else"
echo "========================================"
AGE=18

if [ $AGE -ge 18 ]; then
    echo "You are eligible to vote."
else
    echo "You are too young to vote."
fi
echo ""

# -----------------------------------------------------------------------------
# Example 2: String Comparisons
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 2: String Comparisons"
echo "========================================"
USER="admin"

if [ "$USER" = "admin" ]; then
    echo "Welcome, Administrator!"
elif [ "$USER" = "guest" ]; then
    echo "Welcome, Guest! You have limited access."
else
    echo "Access Denied."
fi
echo ""

# -----------------------------------------------------------------------------
# Example 3: File Test Operators
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 3: File Testing"
echo "========================================"
FILE="test_file.txt"
touch "$FILE"

if [ -f "$FILE" ]; then
    echo "The file '$FILE' exists and is a regular file."
fi

if [ -w "$FILE" ]; then
    echo "We have write permission to '$FILE'."
fi

rm "$FILE"
echo ""

# -----------------------------------------------------------------------------
# Example 4: For Loop (List)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 4: For Loop (Over a list)"
echo "========================================"
echo "Processing fruits:"
for FRUIT in apple banana cherry; do
    echo "I love eating $FRUIT!"
done
echo ""

# -----------------------------------------------------------------------------
# Example 5: For Loop (Range/C-Style)
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 5: For Loop (Counting)"
echo "========================================"
echo "Counting to 5:"
for (( i=1; i<=5; i++ )); do
    echo "Number: $i"
done
echo ""

# -----------------------------------------------------------------------------
# Example 6: While Loop
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 6: While Loop"
echo "========================================"
COUNTER=3
echo "Countdown:"
while [ $COUNTER -gt 0 ]; do
    echo "$COUNTER..."
    let COUNTER--
done
echo "Liftoff!"
echo ""

# -----------------------------------------------------------------------------
# Example 7: Case Statement
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 7: Case Statement"
echo "========================================"
DAY="Monday"

case $DAY in
    Monday|Tuesday|Wednesday|Thursday|Friday)
        echo "It's a weekday. Time to work!"
        ;;
    Saturday|Sunday)
        echo "It's the weekend! Relax."
        ;;
    *)
        echo "Unknown day format."
        ;;
esac
echo ""

# -----------------------------------------------------------------------------
# Example 8: Functions
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 8: Functions"
echo "========================================"

greet_user() {
    local NAME=$1
    echo "Hello, $NAME! Welcome to the system."
}

# Calling the function
greet_user "Priya"
greet_user "Rahul"
echo ""

# -----------------------------------------------------------------------------
# Example 9: Arrays
# -----------------------------------------------------------------------------
echo "========================================"
echo "EXAMPLE 9: Arrays"
echo "========================================"
# Defining an array
CITIES=("Mumbai" "Delhi" "Bangalore" "Chennai")

echo "First city: ${CITIES[0]}"
echo "All cities: ${CITIES[@]}"
echo "Number of cities: ${#CITIES[@]}"

echo "Looping through array:"
for CITY in "${CITIES[@]}"; do
    echo " - $CITY"
done
echo ""

# =============================================================================
# 🎉 Congratulations! You've learned how to control script flow!
# =============================================================================
