Create a file named:

```text id="ysu77z"
README.md
```

Then paste this content inside it:

````markdown id="k3yrv0"
# Hybrid Public-Key Cryptosystem (RSA + Diffie–Hellman)

## Overview

This project implements a Hybrid Public-Key Cryptosystem using RSA and Diffie–Hellman algorithms in Python.

The project combines:
- RSA for authentication and public-key encryption
- Diffie–Hellman for secure shared key exchange
- XOR-based symmetric encryption for message confidentiality

This hybrid approach improves both security and efficiency in secure communication systems.

---

# Features

- RSA Key Generation
- RSA Encryption and Decryption
- Diffie–Hellman Key Exchange
- Shared Secret Key Generation
- Secure Message Encryption
- Secure Message Decryption
- Simple Python Implementation

---

# Technologies Used

- Python 3
- RSA Library
- VS Code / PyCharm

---

# Project Structure

```text
HybridCryptoSystem/
│
├── main.py
├── rsa_module.py
├── diffie_hellman.py
├── encryption.py
└── README.md
```

---

# Installation

## Step 1: Clone Repository

```bash
git clone https://github.com/yourusername/HybridCryptoSystem.git
```

---

## Step 2: Open Project Folder

```bash
cd HybridCryptoSystem
```

---

## Step 3: Install Required Library

```bash
pip install rsa
```

---

# Running the Project

Run the following command:

```bash
python main.py
```

If Python 3 is installed:

```bash
python3 main.py
```

---

# Working Process

1. RSA public and private keys are generated.
2. Diffie–Hellman key exchange generates a shared secret key.
3. Sender encrypts message using shared key.
4. Receiver decrypts message using same key.
5. RSA verifies secure communication.

---

# Sample Output

```text
===== RSA KEY GENERATION =====

Public Key:
PublicKey(82349, 65537)

===== DIFFIE-HELLMAN KEY EXCHANGE =====

Shared Key for A: 2
Shared Key for B: 2

Enter Message: Hello

Encrypted Message: Jgnnm

Decrypted Message: Hello
```

---

# Algorithms Used

## RSA Algorithm

Used for:
- Public-key encryption
- Authentication
- Secure communication

## Diffie–Hellman Algorithm

Used for:
- Secure key exchange
- Shared secret key generation

---

# Advantages

- High security
- Secure key exchange
- Authentication support
- Efficient encryption
- Easy implementation

---

# Applications

- Secure messaging systems
- Online banking
- VPN communication
- Cloud security
- Secure file transfer

---

# Future Enhancements

- AES encryption integration
- GUI development using Tkinter
- Socket programming
- Real-time encrypted chat application

---

# Author

Rakshitha K

---

# License

This project is for educational purposes.
````
