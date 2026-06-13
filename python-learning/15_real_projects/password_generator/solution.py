import string
import random

def get_user_preferences():
    while True:
        try:
            length = int(input("Password length (min 4): "))
            if length < 4:
                print("Length must be at least 4.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    use_upper = input("Include uppercase letters? (y/n): ").lower() == 'y'
    use_numbers = input("Include numbers? (y/n): ").lower() == 'y'
    use_symbols = input("Include symbols? (y/n): ").lower() == 'y'

    return length, use_upper, use_numbers, use_symbols

def generate_password(length, use_upper, use_numbers, use_symbols):
    char_pool = string.ascii_lowercase
    password = []

    # Ensure at least one character from each selected category
    if use_upper:
        char_pool += string.ascii_uppercase
        password.append(random.choice(string.ascii_uppercase))
    if use_numbers:
        char_pool += string.digits
        password.append(random.choice(string.digits))
    if use_symbols:
        char_pool += string.punctuation
        password.append(random.choice(string.punctuation))

    # Fill the rest
    while len(password) < length:
        password.append(random.choice(char_pool))

    # Shuffle the list to randomize positions of guaranteed characters
    random.shuffle(password)
    
    return "".join(password)

def main():
    print("--- Password Generator ---")
    length, use_upper, use_numbers, use_symbols = get_user_preferences()
    
    password = generate_password(length, use_upper, use_numbers, use_symbols)
    print(f"\nGenerated Password: {password}")

if __name__ == "__main__":
    main()
