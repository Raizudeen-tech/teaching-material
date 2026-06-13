"""
Phase 7: Strings - Exercises
==============================
Complete each exercise by replacing the 'pass' statements
and '...' placeholders with your own code.

Test your solutions by running this file:
    python exercises.py

Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Challenging
"""


# ============================================================
# EXERCISE 1: Reverse a String ⭐
# ============================================================
# Ask the user for a string and print it reversed.
#
# Expected behavior:
#   Input:  Enter a string: Hello World
#   Output: Reversed: dlroW olleH
#
# Hint: Use string slicing with a negative step: text[::-1]
#       OR use a loop to build the reversed string character by character.

def reverse_string():
    print("--- Reverse a String ---")
    # Step 1: Get a string from the user
    # Step 2: Reverse it
    # Step 3: Print the reversed string
    pass


# ============================================================
# EXERCISE 2: Palindrome Checker ⭐⭐
# ============================================================
# Check if a given string is a palindrome (reads the same
# forwards and backwards).
#
# Make it case-insensitive and ignore spaces.
#
# Examples of palindromes:
#   "madam"       → Yes
#   "racecar"     → Yes
#   "Race Car"    → Yes (ignore case and spaces)
#   "hello"       → No
#   "A man a plan a canal Panama" → Yes
#
# Expected behavior:
#   Input:  Enter a string: Race Car
#   Output: "Race Car" is a palindrome!
#
# Hint: Convert to lowercase with .lower() and remove spaces
#       with .replace(" ", ""). Then compare with its reverse.

def palindrome_checker():
    print("--- Palindrome Checker ---")
    # Step 1: Get a string from the user
    # Step 2: Clean it (lowercase, remove spaces)
    # Step 3: Check if cleaned string equals its reverse
    # Step 4: Print the result
    pass


# ============================================================
# EXERCISE 3: Word Counter ⭐⭐
# ============================================================
# Ask the user to enter a sentence and count:
#   - Total number of characters (including spaces)
#   - Total number of characters (excluding spaces)
#   - Number of words
#   - Number of vowels
#   - Number of consonants
#
# Expected behavior:
#   Input:  Enter a sentence: Hello World
#   Output:
#     Total characters (with spaces): 11
#     Total characters (no spaces): 10
#     Words: 2
#     Vowels: 3
#     Consonants: 7
#
# Hint: Use len() for character count, split() for word count.
#       Use a loop to count vowels (check if char in "aeiouAEIOU").
#       Consonants = alphabetic characters that aren't vowels.

def word_counter():
    print("--- Word Counter ---")
    # Step 1: Get a sentence from the user
    # Step 2: Count total characters (with and without spaces)
    # Step 3: Count words using split()
    # Step 4: Count vowels and consonants using a loop
    # Step 5: Print all the statistics
    pass


# ============================================================
# EXERCISE 4: Caesar Cipher (Simple Encryption) ⭐⭐⭐
# ============================================================
# Implement a simple Caesar cipher that shifts each letter
# by a given number of positions in the alphabet.
#
# Rules:
#   - Only shift letters (a-z, A-Z). Leave numbers, spaces,
#     and punctuation unchanged.
#   - Wrap around: 'z' shifted by 1 becomes 'a'.
#   - Preserve case: 'A' shifted by 1 becomes 'B'.
#
# Expected behavior:
#   Input:  Enter message: Hello World!
#           Enter shift: 3
#   Output: Encrypted: Khoor Zruog!
#
#   To decrypt, shift by -3 (or 26 - 3 = 23).
#
# Hint: Use ord() to get the ASCII code of a character.
#       Use chr() to convert an ASCII code back to a character.
#       For lowercase: shifted = (ord(char) - ord('a') + shift) % 26 + ord('a')
#       For uppercase: shifted = (ord(char) - ord('A') + shift) % 26 + ord('A')

def caesar_cipher():
    print("--- Caesar Cipher ---")
    # Step 1: Get the message and shift value from the user
    # Step 2: Loop through each character
    # Step 3: If it's a letter, shift it. Otherwise, keep it as is.
    # Step 4: Build the encrypted message
    # Step 5: Print the result
    pass


# ============================================================
# EXERCISE 5: Basic Email Validator ⭐⭐
# ============================================================
# Check if an email address is valid based on these simple rules:
#   1. Contains exactly one '@' symbol
#   2. Has at least one character before '@'
#   3. Has at least one '.' after '@'
#   4. Has at least one character after the last '.'
#   5. No spaces anywhere
#   6. Doesn't start or end with '@' or '.'
#
# Expected behavior:
#   Input:  Enter email: user@example.com
#   Output: Valid email ✓
#
#   Input:  Enter email: user@.com
#   Output: Invalid email ✗ — No characters between @ and .
#
# Hint: Use count('@') to check for exactly one '@'.
#       Use split('@') to separate the parts.
#       Use find('.') on the domain part.

def email_validator():
    print("--- Basic Email Validator ---")
    # Step 1: Get an email from the user
    # Step 2: Check each validation rule
    # Step 3: Print whether it's valid or not, with the reason
    pass


# ============================================================
# EXERCISE 6: Capitalize First Letter of Each Word ⭐⭐
# ============================================================
# Ask the user for a sentence and capitalize the first letter
# of each word WITHOUT using the built-in title() method.
#
# Expected behavior:
#   Input:  Enter a sentence: hello world from python
#   Output: Hello World From Python
#
# Hint: Split the sentence into words, capitalize each word's
#       first letter using indexing (word[0].upper() + word[1:]),
#       then join them back together.

def capitalize_words():
    print("--- Capitalize First Letter ---")
    # Step 1: Get a sentence from the user
    # Step 2: Split into words
    # Step 3: Capitalize first letter of each word (without title())
    # Step 4: Join words back together
    # Step 5: Print the result
    pass


# ============================================================
# EXERCISE 7: String Compression ⭐⭐⭐
# ============================================================
# Implement basic string compression using character counts.
#
# Examples:
#   "aabcccccaaa"  → "a2b1c5a3"
#   "abcdef"       → "abcdef" (compressed is NOT shorter, return original)
#   "aaabbb"       → "a3b3"
#
# Rules:
#   - Count consecutive occurrences of each character
#   - If the compressed string is not shorter than the original,
#     return the original string
#
# Expected behavior:
#   Input:  Enter a string: aabcccccaaa
#   Output: Compressed: a2b1c5a3
#
# Hint: Loop through the string, keeping track of the current
#       character and its count. When the character changes,
#       append the character and count to the result.

def string_compression():
    print("--- String Compression ---")
    # Step 1: Get a string from the user
    # Step 2: Loop through, counting consecutive characters
    # Step 3: Build compressed string
    # Step 4: Return original if compressed is not shorter
    # Step 5: Print the result
    pass


# ============================================================
# Run the exercises — uncomment the ones you want to test
# ============================================================
if __name__ == "__main__":
    # Uncomment one at a time to test your solutions:

    # reverse_string()
    # palindrome_checker()
    # word_counter()
    # caesar_cipher()
    # email_validator()
    # capitalize_words()
    # string_compression()

    print("\nUncomment the exercises in the main block to test them!")
