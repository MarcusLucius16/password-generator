import random
import string
def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password
while True:
        


    length = int(input("Password length: "))

    password = generate_password(length)

    print("Generated password:", password)
