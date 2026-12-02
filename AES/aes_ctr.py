# Teshedra Townsend
# COSC 5367 Cryptography
# 09/13/2025
# aes_ctr.py – AES in Counter (CTR) mode


from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from os import urandom

BLOCK_SIZE = 16
KEY_SIZE = 16

# ------------------------------------------------------------
# Encrypt function
# Parameters:
#   plaintext (string, ASCII only)
#   key (16-byte key, generated externally with urandom)
# Returns:
#   tuple (ciphertext, nonce)
# ------------------------------------------------------------
def encrypt(plaintext, key):
    # Convert plaintext string to bytes
    plain_bytes = bytes(plaintext, 'ascii')

    # Generate a random nonce (block size = 16 bytes)
    nonce = urandom(BLOCK_SIZE)

    # Create AES cipher in CTR mode
    aes_ctr_encryptor = Cipher(
        algorithms.AES(key),
        modes.CTR(nonce)
    ).encryptor()

    # Encrypt plaintext
    ciphertext = aes_ctr_encryptor.update(plain_bytes) + aes_ctr_encryptor.finalize()

    # Return ciphertext and nonce as tuple
    return (ciphertext, nonce)


# ------------------------------------------------------------
# Decrypt function
# Parameters:
#   ciphertext (bytes)
#   key (16-byte key)
#   nonce (bytes, from encrypt)
# Returns:
#   plaintext (string, ASCII)
# ------------------------------------------------------------
def decrypt(ciphertext, key, nonce):
    # Create AES cipher in CTR mode with same key + nonce
    aes_ctr_decryptor = Cipher(
        algorithms.AES(key),
        modes.CTR(nonce)
    ).decryptor()

    # Decrypt ciphertext
    plain_bytes = aes_ctr_decryptor.update(ciphertext) + aes_ctr_decryptor.finalize()

    # Convert bytes back to ASCII string
    plaintext = plain_bytes.decode('ascii')

    return plaintext



