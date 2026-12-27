import string
import secrets
import math


# Function to generate a secure password
def generate_password(length):

    # Character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special = string.punctuation

    # Combine all character sets
    all_characters = lowercase + uppercase + digits + special

    # Ensure at least one character from each category
    password = [
        secrets.choice(lowercase),
        secrets.choice(uppercase),
        secrets.choice(digits),
        secrets.choice(special)
    ]

    # Generate remaining characters
    for i in range(length - 4):
        password.append(secrets.choice(all_characters))

    # Securely shuffle password characters
    secrets.SystemRandom().shuffle(password)

    # Convert list into string using join()
    final_password = ''.join(password)

    return final_password


# Function to calculate password entropy
def calculate_entropy(length):

    character_pool = (
        string.ascii_lowercase
        + string.ascii_uppercase
        + string.digits
        + string.punctuation
    )

    pool_size = len(set(character_pool))

    entropy = length * math.log2(pool_size)

    return entropy


# Main Program
print("=" * 50)
print("       ENTERPRISE RANDOM PASSWORD GENERATOR")
print("=" * 50)

try:

    # Take password length from user
    length = int(input("Enter password length (Minimum 15): "))

    # Validate password length
    if length < 15:
        print("Error: Password length must be at least 15.")

    elif length > 128:
        print("Error: Maximum password length is 128.")

    else:

        # Generate password
        password = generate_password(length)

        # Calculate entropy
        entropy = calculate_entropy(length)

        # Display output
        print("\nPassword Generated Successfully!")
        print("-" * 50)

        print("Your Secure Password:", password)

        print("Password Length:", len(password))

        print("Password Entropy:", round(entropy, 2), "bits")

        print("-" * 50)
        print("Keep your password safe!")

except ValueError:
    print("Invalid Input! Please enter a valid integer.")

except Exception as e:
    print("An unexpected error occurred:", e)