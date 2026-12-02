# Teshedra Townsend
# COSC 5367 Cryptography
# 10/3/2025
# rsa_suite.py - RSA Suite

import base64
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes


def generate_keys(private_key_filename: str, public_key_filename: str, size: int) -> None:
    """
    Generate an RSA private/public key pair and save them to separate files.

    Args:
        private_key_filename: File name for storing the private key (PEM format)
        public_key_filename: File name for storing the public key (PEM format)
        size: Key size in bits (e.g., 2048 or 4096)
    """
    # Generate private key
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=size,
        backend=default_backend()
    )

    # Serialize and save private key
    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    )
    with open(private_key_filename, 'wb') as f:
        f.write(private_pem)

    # Serialize and save public key
    public_key = private_key.public_key()
    public_pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )
    with open(public_key_filename, 'wb') as f:
        f.write(public_pem)


def encrypt_message(plaintext_filename: str, ciphertext_filename: str, public_key_filename: str) -> None:
    """
    Encrypt plaintext from a file using the recipient's RSA public key.

    Args:
        plaintext_filename: Path to the file containing the plaintext (UTF-8 text)
        ciphertext_filename: Path to store the encrypted message (binary)
        public_key_filename: Path to the PEM file containing the public key
    """
    # Load public key
    with open(public_key_filename, "rb") as key_file:
        public_key = serialization.load_pem_public_key(
            key_file.read(),
            backend=default_backend()
        )

    # Read plaintext
    with open(plaintext_filename, "r", encoding="utf-8") as f:
        plaintext = f.read().encode("utf-8")

    # Encrypt with OAEP + SHA256
    encrypted_bytes = public_key.encrypt(
        plaintext,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    # Base64 encode the ciphertext before saving
    encrypted_base64 = base64.b64encode(encrypted_bytes)

    # Save to file (binary mode)
    with open(ciphertext_filename, "wb") as f:
        f.write(encrypted_base64)


def decrypt_message(ciphertext_filename: str, private_key_filename: str) -> str:
    """
    Decrypt ciphertext from a file using the corresponding RSA private key.

    Args:
        ciphertext_filename: Path to the encrypted (base64) ciphertext file
        private_key_filename: Path to the PEM file containing the private key

    Returns:
        The decrypted plaintext as a UTF-8 string
    """
    # Load private key
    with open(private_key_filename, "rb") as key_file:
        private_key = serialization.load_pem_private_key(
            key_file.read(),
            password=None,
            backend=default_backend()
        )

    # Read and base64-decode ciphertext
    with open(ciphertext_filename, "rb") as f:
        encrypted_base64 = f.read()
    encrypted_bytes = base64.b64decode(encrypted_base64)

    # Decrypt using OAEP + SHA256
    decrypted_bytes = private_key.decrypt(
        encrypted_bytes,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    return decrypted_bytes.decode("utf-8")


#if __name__ == '__main__':
   # generate_keys('private_key.pem', 'public_key.pem', 2048)
   # encrypt_message('message.txt', 'ciphertext.bin', 'public_key.pem')
    #print(decrypt_message('ciphertext.bin', 'private_key.pem'))
