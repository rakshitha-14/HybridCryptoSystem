import rsa

# Generate RSA keys
def generate_rsa_keys():
    public_key, private_key = rsa.newkeys(512)
    return public_key, private_key

# Encrypt message using RSA
def rsa_encrypt(message, public_key):
    return rsa.encrypt(message.encode(), public_key)

# Decrypt message using RSA
def rsa_decrypt(cipher_text, private_key):
    return rsa.decrypt(cipher_text, private_key).decode()