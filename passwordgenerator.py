import random

def generate_password(length=12):
    """Generate a random password containing letters, digits, and special characters."""
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()"
    password = ''.join(random.choice(characters) for _ in range(length))
    return password
print("Welcome to the Password Generator!")
length = input("Enter the desired password length (default is 12): ")   

if length == "":
    length = 12
elif length.isdigit() and int(length) > 0:
    length = int(length)
else:
    print("Invalid input. Using default length of 12.")

password = generate_password(length)
print(f"Generated password: {password}")

generate_password()