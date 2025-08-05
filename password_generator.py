import random
import string
import pyperclip


def generate_password(length=12, use_digits=True, use_symbols=True, use_upper=True, use_lower=True):
    characters = ""
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation
    if use_upper:
        characters += string.ascii_uppercase
    if use_lower:
        characters += string.ascii_lowercase

    if not characters:
        print("⚠️ No character sets selected. Cannot generate password.")
        return ""

    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def prompt_user():
    try:
        length = int(input("🔢 Enter password length (e.g., 12): "))
        use_digits = input("Include digits? (y/n): ").lower() == 'y'
        use_symbols = input("Include symbols? (y/n): ").lower() == 'y'
        use_upper = input("Include uppercase letters? (y/n): ").lower() == 'y'
        use_lower = input("Include lowercase letters? (y/n): ").lower() == 'y'

        password = generate_password(length, use_digits, use_symbols, use_upper, use_lower)
        if password:
            print(f"\n🔐 Your generated password is: \033[92m{password}\033[0m")
            pyperclip.copy(password)
            print("📋 Password copied to clipboard!")

    except ValueError:
        print("❌ Invalid input. Please enter a number for length.")

if __name__ == "__main__":
    prompt_user()
