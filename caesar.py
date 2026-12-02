def encrypt(plaintext):
    ciphertext = ''
    for p in plaintext:
          c = ord(p) + 3
          if c > ord('Z'):
              c = c - 26
          ciphertext += chr(c)

    return ciphertext

def decrypt(ciphertext):
    plaintext = ''
    for c in ciphertext:
        p = ord(c) - 3
        if p < ord('A'):
            p = p + 26
        plaintext += chr(p)

    return plaintext

ptext = 'LOCKTHETARGET'
ctext = encrypt(ptext)
print(ctext)

ptext2 = decrypt(ctext)
print(ptext2)
