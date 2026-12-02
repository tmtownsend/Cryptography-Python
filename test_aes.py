import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

# Generate a random key and IV (Initialization Vector)
key = os.urandom(32) # For AES-256
iv = os.urandom(16)  # For CBC, CFB, OFB modes

# Create a Cipher object for AES in CBC mode
cipher = Cipher(algorithms.AES(key), modes.CBC(iv))

# Get encryptor and decryptor objects
encryptor = cipher.encryptor()
decryptor = cipher.decryptor()

# Now you can use encryptor() and decryptor() to encrypt and decrypt data [1]
