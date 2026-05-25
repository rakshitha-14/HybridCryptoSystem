from rsa_module import *
from diffie_hellman import *
from encryption import *

# ---------------- RSA SECTION ----------------

print("===== RSA KEY GENERATION =====")

public_key, private_key = generate_rsa_keys()

print("Public Key:")
print(public_key)

print("\nPrivate Key:")
print(private_key)

# ---------------- DIFFIE-HELLMAN SECTION ----------------

print("\n===== DIFFIE-HELLMAN KEY EXCHANGE =====")

# User A
private_a = generate_private_key()
public_a = generate_public_key(private_a)

# User B
private_b = generate_private_key()
public_b = generate_public_key(private_b)

print("User A Public Key:", public_a)
print("User B Public Key:", public_b)

# Shared secret
shared_key_a = generate_shared_key(public_b, private_a)
shared_key_b = generate_shared_key(public_a, private_b)

print("\nShared Key for A:", shared_key_a)
print("Shared Key for B:", shared_key_b)

# ---------------- MESSAGE ENCRYPTION ----------------

message = input("\nEnter Message: ")

encrypted_message = encrypt_message(message, shared_key_a)

print("\nEncrypted Message:", encrypted_message)

decrypted_message = decrypt_message(encrypted_message, shared_key_b)

print("\nDecrypted Message:", decrypted_message)

# ---------------- RSA ENCRYPTION ----------------

print("\n===== RSA ENCRYPTION =====")

rsa_cipher = rsa_encrypt(message, public_key)

print("\nRSA Encrypted Message:")
print(rsa_cipher)

rsa_plain = rsa_decrypt(rsa_cipher, private_key)

print("\nRSA Decrypted Message:")
print(rsa_plain)