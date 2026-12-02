# Teshedra Townsend
# COSC 5367 Cryptography
# 9/26/25
#hashvalues.py - Hash Values

import hashlib

def compute_hashes(filename):
    try:
        with open(filename, "rb") as f:
            file_data = f.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return
    except IOError:
        print(f"Error: Could not read file '{filename}'.")
        return

    # Calculate hashes
    md5_hash = hashlib.md5(file_data).hexdigest()
    sha1_hash = hashlib.sha1(file_data).hexdigest()
    sha256_hash = hashlib.sha256(file_data).hexdigest()
    sha3_256_hash = hashlib.sha3_256(file_data).hexdigest()

    # Print results
    print(f"\nMD5      = {md5_hash}")
    print(f"SHA1     = {sha1_hash}")
    print(f"SHA256   = {sha256_hash}")
    print(f"SHA3-256 = {sha3_256_hash}")

if __name__ == "__main__":
    filename = input("Enter the name of the file to hash: ")
    print(f"File to hash: {filename}")
    compute_hashes(filename)
