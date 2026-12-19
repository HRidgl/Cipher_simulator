import random

plaintext = "hello this is my plaintext"

def caesar_cipher_key():
    choice = input("Do you already have a chosen key or want a random key (chosen/random)? ").lower()
    if choice == "chosen":
        key = int(input("Enter your key shift value: "))
    else:
        key = random.randint(0, 25)
    return key


def caesar_cipher(plaintext):
    key = caesar_cipher_key()
    ciphertext = ""
    for letter in plaintext:
        if letter == " ":
             ciphertext += letter
        else:
            initial_value = ord(letter) - 97
            shifted_value = (initial_value + key) % 26
            ciphertext_letter = chr(shifted_value + 97)
            ciphertext += ciphertext_letter
    return ciphertext


print(caesar_cipher(plaintext))