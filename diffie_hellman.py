import random

# Prime number and primitive root
P = 23
G = 5

# Generate private key
def generate_private_key():
    return random.randint(1, 10)

# Generate public key
def generate_public_key(private_key):
    return pow(G, private_key, P)

# Generate shared secret key
def generate_shared_key(public_key, private_key):
    return pow(public_key, private_key, P)