import secrets
import string

def generate_password(length=16):
    if length < 4:
        raise ValueError("Password length should be at least 4 characters long.")

    #Character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation

    #Ensure at least one characters from each category
    password = [
        secrets.choice(lowercase),
        secrets.choice(uppercase),
        secrets.choice(digits),
        secrets.choice(symbols)
    ]

    #Fill in the rest of the password length
    all_characters = lowercase + uppercase + digits + symbols
    password += [secrets.choice(all_characters) for _ in range(length - 4)]

    #Shuffle the rest
    secrets.SystemRandom().shuffle(password)

    return ''.join(password)