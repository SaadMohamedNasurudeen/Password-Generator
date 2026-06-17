import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

while True:
    try:
        length = int(input("\nEnter password length (or 0 to quit): "))
        if length == 0:
            break
        if length < 6:
            print("Please enter at least 6 characters.")
            continue
        print(f"\n🔐 Generated Password: {generate_password(length)}")
    except ValueError:
        print("Please enter a valid number.")