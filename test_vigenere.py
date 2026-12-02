# test_vigenere.py
# ----------------------------------------------------------
# Simple testing script for vigenere.py
# ----------------------------------------------------------

from vigenere import encrypt, decrypt

def run_tests():
    # Example plaintext and key
    plaintext = "Hello, World! This is COSC 5367 Week 02."
    key = "KEY"

    # Encrypt
    ciphertext = encrypt(plaintext, key)
    print("Plaintext :", plaintext)
    print("Key       :", key)
    print("Ciphertext:", ciphertext)

    # Decrypt
    decrypted = decrypt(ciphertext, key)
    print("Decrypted :", decrypted)

    # Check if decryption matches cleaned plaintext
    from vigenere import clean_plaintext
    expected = clean_plaintext(plaintext)
    print("Expected  :", expected)
    print("Match?    :", decrypted == expected)

if __name__ == "__main__":
    run_tests()
