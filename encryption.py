# Simple XOR encryption

def encrypt_message(message, key):
    encrypted = ""

    for char in message:
        encrypted += chr(ord(char) ^ key)

    return encrypted

def decrypt_message(cipher, key):
    decrypted = ""

    for char in cipher:
        decrypted += chr(ord(char) ^ key)

    return decrypted