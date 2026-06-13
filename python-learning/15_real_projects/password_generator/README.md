# Password Generator

Create a customizable password generator.

## Requirements
1. Ask the user for the desired password length.
2. Ask if they want to include:
   - Uppercase letters
   - Numbers
   - Special characters
3. Generate a random password based on their choices.
4. Ensure the password contains at least one character from each selected category.

## Hints
- Use the `random` module.
- The `string` module has useful constants like `string.ascii_letters`, `string.digits`, and `string.punctuation`.
- You might want to use `random.choice()` or `random.sample()`.
