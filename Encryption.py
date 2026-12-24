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


def vigenere_cipher_key(plaintext):
    choice = input("Do you already have a chosen key or want a random key (chosen/random)? ").lower()
    if choice == "chosen":
        key = int(input("Enter your keyword key: "))
    else:
        key = ""
        for i in range(len(plaintext)):
            key += random.randint(97, 112)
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


def vigenere_cipher_encryption(plaintext, key):
    key = vigenere_cipher_encryption(plaintext)
    ciphertext = ""
    keywordIndex = 0
    print(key)
    for i in range(len(plaintext)):
        if plaintext[i] == " ":
            ciphertext += " "
        else:
            letter = key[keywordIndex]
            initial_value = ord(plaintext[i]) - 97
            shifted_value = (initial_value + ord(letter) - 97) % 26
            ciphertext_letter = chr(shifted_value + 97)
            ciphertext += ciphertext_letter
            keywordIndex = (keywordIndex + 1) % len(key)
    return ciphertext




def encrypt(plaintext = default_plaintext):
    cipher = input("Please enter the cipher you want to use? ").upper()
    match cipher:
        case "CAESAR":
            ciphertext = caesar_cipher_encryption(plaintext)
        case "VIGENERE":
            ciphertext = vigenere_cipher_encryption(plaintext, "a")
        case _:
            print(cipher, " is not a listed cipher")
            encrypt(plaintext)
    print(plaintext, " encrypted using the ", cipher, "cipher is ", ciphertext)