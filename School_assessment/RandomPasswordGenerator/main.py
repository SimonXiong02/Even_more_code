#This program generates random passwords

import Generator

if __name__ == "__main__":
    length = int(input("Enter password length : "))
    print("Generated password : ", Generator.generate_password(length))