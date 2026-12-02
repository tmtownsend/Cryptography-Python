
from Crypto.Cipher import AES
from Crypto.Util import Counter
from binascii import unhexlify

# Provided values
key_hex = "1c2669e2f517167059752dce9eedb0e9"
nonce_hex = "0c8c0ec5b3a13b6efd0ae473a818c885"
ciphertext_hex = "ede31c98f758c5eea8378f53a0f9e3e6ead465a247068040a6b06b25202bc1cf60a09761"

# Convert hex to bytes
key = unhexlify(key_hex)
nonce = unhexlify(nonce_hex)
ciphertext = unhexlify(ciphertext_hex)

# Convert nonce to integer for counter
initial_value = int.from_bytes(nonce, byteorder='big')
ctr = Counter.new(128, initial_value=initial_value)

# Create cipher and decrypt
cipher = AES.new(key, AES.MODE_CTR, counter=ctr)
plaintext = cipher.decrypt(ciphertext)

# Print result
print("Decrypted plaintext:", plaintext.decode(errors='replace'))
