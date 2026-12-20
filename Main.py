# Importing the relevant modules
import random

# Default plaintext incase the user does not have a specific message to decrypt
default_plaintext = "hello this is my plaintext"


def caesar_cipher_key():
    choice = input("Do you already have a chosen key or want a random key (chosen/random)? ").lower()
    if choice == "chosen":
        key = int(input("Enter your key shift value: "))
    else:
        key = random.randint(0, 25)
    return key


def caesar_cipher_encryption(plaintext):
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


def caesar_cipher_decryption(ciphertext, key):
    plaintext = ""
    for letter in ciphertext:
        if letter == " ":
            plaintext += letter
        else:
            initial_value = ord(letter) - 97
            shifted_value = (initial_value - key) % 26
            plaintext_letter = chr(shifted_value + 97)
            plaintext += plaintext_letter
    return plaintext


def encrypt(plaintext = default_plaintext):
    cipher = input("Please enter the cipher you want to use? ").upper()
    match cipher:
        case "CAESAR":
            ciphertext = caesar_cipher_encryption(plaintext)
        case _:
            print(cipher, " is not a listed cipher")
            encrypt(plaintext)
    print(plaintext, " encrypted using the ", cipher, "cipher is ", ciphertext)


def main():
    action = input("Do you want to encrypt or decrypt (enc/dec)? ").lower()
    if action == "enc":
        decision = input("Do you have a chosen plaintext message? ").lower()
        if decision == "no":
            encrypt()
        else:
            plaintext = input("Enter your plaintext message: ")
            encrypt(plaintext)
    elif action == "dec":
        ciphertext = input("Enter your plaintext message: ")
        key = int(input("Enter the key: "))
        caesar_cipher_decryption(ciphertext, key)

        

main()