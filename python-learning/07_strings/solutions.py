"""
Phase 7: Strings - Solutions
==============================
Full solutions to all exercises. Try to solve them yourself
before looking here!
"""


# ============================================================
# SOLUTION 1: Reverse a String
# ============================================================

def reverse_string():
    print("--- Reverse a String ---")
    text = input("Enter a string: ")

    # Method 1: Slicing (simplest)
    reversed_text = text[::-1]
    print(f"Reversed (slicing): {reversed_text}")

    # Method 2: Loop (for understanding)
    reversed_loop = ""
    for char in text:
        reversed_loop = char + reversed_loop  # Prepend each character
    print(f"Reversed (loop):    {reversed_loop}")


# ============================================================
# SOLUTION 2: Palindrome Checker
# ============================================================

def palindrome_checker():
    print("--- Palindrome Checker ---")
    original = input("Enter a string: ")

    # Clean: lowercase and remove spaces
    cleaned = original.lower().replace(" ", "")

    # Check if palindrome
    if cleaned == cleaned[::-1]:
        print(f'"{original}" is a palindrome! ✓')
    else:
        print(f'"{original}" is NOT a palindrome. ✗')


# ============================================================
# SOLUTION 3: Word Counter
# ============================================================

def word_counter():
    print("--- Word Counter ---")
    sentence = input("Enter a sentence: ")

    # Total characters
    total_chars = len(sentence)
    chars_no_spaces = len(sentence.replace(" ", ""))

    # Word count
    words = sentence.split()
    word_count = len(words)

    # Vowels and consonants
    vowels = 0
    consonants = 0
    vowel_set = "aeiouAEIOU"

    for char in sentence:
        if char.isalpha():  # Only count letters
            if char in vowel_set:
                vowels += 1
            else:
                consonants += 1

    print(f"\nResults for: '{sentence}'")
    print(f"  Total characters (with spaces): {total_chars}")
    print(f"  Total characters (no spaces):   {chars_no_spaces}")
    print(f"  Words:      {word_count}")
    print(f"  Vowels:     {vowels}")
    print(f"  Consonants: {consonants}")


# ============================================================
# SOLUTION 4: Caesar Cipher
# ============================================================

def caesar_cipher():
    print("--- Caesar Cipher ---")
    message = input("Enter message: ")
    shift = int(input("Enter shift (positive=encrypt, negative=decrypt): "))

    result = ""

    for char in message:
        if char.isalpha():
            # Determine the base (uppercase or lowercase)
            if char.isupper():
                base = ord('A')
            else:
                base = ord('a')

            # Shift the character
            shifted = (ord(char) - base + shift) % 26 + base
            result += chr(shifted)
        else:
            # Non-letter characters remain unchanged
            result += char

    print(f"Original:  {message}")
    print(f"Shift:     {shift}")
    print(f"Result:    {result}")


# ============================================================
# SOLUTION 5: Basic Email Validator
# ============================================================

def email_validator():
    print("--- Basic Email Validator ---")
    email = input("Enter email: ")

    # Check each rule
    is_valid = True
    reason = ""

    # Rule 5: No spaces
    if " " in email:
        is_valid = False
        reason = "Email contains spaces"
    # Rule 1: Exactly one '@'
    elif email.count("@") != 1:
        is_valid = False
        reason = "Email must contain exactly one '@'"
    else:
        local, domain = email.split("@")

        # Rule 2: At least one character before '@'
        if len(local) == 0:
            is_valid = False
            reason = "No characters before '@'"
        # Rule 3: At least one '.' after '@'
        elif "." not in domain:
            is_valid = False
            reason = "No '.' found in domain part"
        # Rule 4: At least one character after the last '.'
        elif domain.endswith("."):
            is_valid = False
            reason = "No characters after the last '.'"
        # Rule 6: Doesn't start or end with '@' or '.'
        elif email.startswith(".") or email.startswith("@"):
            is_valid = False
            reason = "Email starts with invalid character"
        elif domain.startswith("."):
            is_valid = False
            reason = "No characters between '@' and '.'"

    if is_valid:
        print(f"'{email}' → Valid email ✓")
    else:
        print(f"'{email}' → Invalid email ✗ — {reason}")


# ============================================================
# SOLUTION 6: Capitalize First Letter of Each Word
# ============================================================

def capitalize_words():
    print("--- Capitalize First Letter ---")
    sentence = input("Enter a sentence: ")

    words = sentence.split()
    capitalized_words = []

    for word in words:
        if len(word) > 0:
            # Capitalize first letter, keep the rest as is
            new_word = word[0].upper() + word[1:]
            capitalized_words.append(new_word)

    result = " ".join(capitalized_words)
    print(f"Original:    {sentence}")
    print(f"Capitalized: {result}")

    # Compare with built-in title()
    print(f"title():     {sentence.title()}")


# ============================================================
# SOLUTION 7: String Compression
# ============================================================

def string_compression():
    print("--- String Compression ---")
    text = input("Enter a string: ")

    if len(text) == 0:
        print("Empty string!")
        return

    compressed = ""
    current_char = text[0]
    count = 1

    for i in range(1, len(text)):
        if text[i] == current_char:
            count += 1
        else:
            compressed += current_char + str(count)
            current_char = text[i]
            count = 1

    # Don't forget the last group!
    compressed += current_char + str(count)

    # Only use compressed if it's actually shorter
    if len(compressed) < len(text):
        print(f"Original:   '{text}' (length {len(text)})")
        print(f"Compressed: '{compressed}' (length {len(compressed)})")
    else:
        print(f"Original:   '{text}' (length {len(text)})")
        print(f"Compressed version '{compressed}' is not shorter.")
        print(f"Returning original: '{text}'")


# ============================================================
# Run the solutions — uncomment the ones you want to test
# ============================================================
if __name__ == "__main__":
    # Uncomment one at a time to test:

    # reverse_string()
    # palindrome_checker()
    # word_counter()
    # caesar_cipher()
    # email_validator()
    # capitalize_words()
    # string_compression()

    print("Uncomment the solutions in the main block to test them!")
