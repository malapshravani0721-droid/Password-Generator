import random
import string

print("=" * 50)
print("      ADVANCED PASSWORD GENERATOR")
print("=" * 50)

while True:
    try:
        length = int(input("\nEnter password length (minimum 8): "))

        if length < 8:
            print("Password length must be at least 8.")
            continue

        uppercase = string.ascii_uppercase
        lowercase = string.ascii_lowercase
        digits = string.digits
        special = "!@#$%^&*()_+-=[]{}|;:,.<>?"

        password = [
            random.choice(uppercase),
            random.choice(lowercase),
            random.choice(digits),
            random.choice(special)
        ]

        all_characters = uppercase + lowercase + digits + special

        for i in range(length - 4):
            password.append(random.choice(all_characters))

        random.shuffle(password)

        generated_password = ''.join(password)

        print("\n===== PASSWORD ANALYSIS =====")
        print(f"Password Length      : {len(generated_password)}")
        print(f"Contains Uppercase   : ✓ Yes")
        print(f"Contains Lowercase   : ✓ Yes")
        print(f"Contains Numbers     : ✓ Yes")
        print(f"Contains Special Char: ✓ Yes")

        print("\n===== GENERATED PASSWORD =====")
        print(generated_password)

        print("\n===== PASSWORD STRENGTH =====")
        print("🟢 Strong")
        print("Security Score: 10/10")

        choice = input("\nGenerate another password? (Y/N): ").upper()

        if choice != 'Y':
            print("\nThank you for using Advanced Password Generator!")
            break

    except ValueError:
        print("Please enter a valid number.")