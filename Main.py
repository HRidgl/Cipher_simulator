# Importing the relevant functions from other files
from Encryption import encrypt
from Decryption import decrypt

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
        decrypt(ciphertext, key)

main()