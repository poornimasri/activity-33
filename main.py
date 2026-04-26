import random
import string

def generate_simple_password(password_length):
    characters = string.ascii_letters+ string.digits
    password = ''.join(random.choices(characters, k=password_length))
    return password

password_length=int(input("Enter your desired password length"))
print(generate_simple_password(password_length)) 