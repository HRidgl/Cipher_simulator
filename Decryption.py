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


def decrypt(ciphertext, key):
    cipher = input("Please enter the cipher you want to decrypt the message with? ").upper()
    match cipher:
        case "CAESAR":
            plaintext = caesar_cipher_decryption(ciphertext, key)
        # case "VIGENERE":
        #     plaintext = vigenere_cipher_decryption(ciphertext, "a")
        case _:
            print(cipher, " is not a listed cipher")
            decrypt(ciphertext, key)
    print(ciphertext, " decrypted using the ", cipher, "cipher is ", plaintext)