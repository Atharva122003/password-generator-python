import random
import string

def generate_password(length=12, use_upper=True, use_lower=True, use_digits=True, use_symbols=True):
    if length < 4:
        print("Password length should be at least 4 for security.\n")
        return None

    chars = ""
    if use_upper: chars += string.ascii_uppercase
    if use_lower: chars += string.ascii_lowercase
    if use_digits: chars += string.digits
    if use_symbols: chars += "!@#$%^&*()-_=+[]{};:,.<>?/"

    if not chars:
        print("No character types selected!\n")
        return None

    # Ensure password has at least one of each selected type
    password = []
    if use_upper: password.append(random.choice(string.ascii_uppercase))
    if use_lower: password.append(random.choice(string.ascii_lowercase))
    if use_digits: password.append(random.choice(string.digits))
    if use_symbols: password.append(random.choice("!@#$%^&*()-_=+[]{};:,.<>?/"))

    # Fill remaining length
    remaining_length = length - len(password)
    password += [random.choice(chars) for _ in range(remaining_length)]
    random.shuffle(password)

    return ''.join(password)

def main():
    print("🔐 Python Password Generator")
    while True:
        try:
            length = int(input("Enter password length (min 4): "))
        except ValueError:
            print("Invalid input! Enter a number.\n")
            continue

        use_upper = input("Include uppercase letters? (y/n): ").strip().lower() == 'y'
        use_lower = input("Include lowercase letters? (y/n): ").strip().lower() == 'y'
        use_digits = input("Include digits? (y/n): ").strip().lower() == 'y'
        use_symbols = input("Include symbols? (y/n): ").strip().lower() == 'y'

        password = generate_password(length, use_upper, use_lower, use_digits, use_symbols)
        if password:
            print(f"\nGenerated Password: {password}\n")

        again = input("Generate another password? (y/n): ").strip().lower()
        if again != 'y':
            print("Goodbye! Stay secure! 🔐")
            break

if __name__ == "__main__":
    main()
