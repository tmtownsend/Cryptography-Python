# Teshedra Townsend
# COSC 5367 Cryptography 2025 FALL 060
# 09/05/2025

# Helper Function to check formatting of the key
def validate(key):
    for ch in key:
        #check if character is NOT a letter or NOT uppercase
        if not ch.isalpha() or not ch.isupper():
            #raise an error if the key is invalid
            raise ValueError("Key needs to have upper case letters")

# Helper Function for plaintext for encryption
def validate_plaintext(text):
    encrypted_text = ''
    for ch in text.upper():  # convert to upper case 
        if 'A' <= ch <= 'Z': # remove all non-uppercase letters
            encrypted_text += ch
    return encrypted_text    #return uppercase only plaintext

# Example of Vigenere Cipher for encryption
def encrypt(plaintext, key):
    cleantext = validate_plaintext(plaintext) #prepare the plaintext per the requirements
    validate(key)  #validate the encryption key 

    # Encrypt
    ciphertext = ''
    key_length = len(key) #store length of key
    for i in range(len(cleantext)):  #loop through each character in the plaintext
        p = ord(cleantext[i]) - ord('A')  #convert plain text character
        k = ord(key[i % key_length]) - ord('A')  #convert key text to character
        c = (p + k) % 26 #encrypt using the Vigenere formlua
        ciphertext += chr(c + ord('A'))   #convert back to character

    return ciphertext #return the final encrypted message

#Example of decryption using the Vigenere Cipher
def decrypt(ciphertext, key):
    validate(key) #validate the key before decrypting

    plaintext = ''  
    key_length = len(key) #store length of key 
    for i in range(len(ciphertext)): #loop through the characters for ciphertext
        c = ord(ciphertext[i]) - ord('A') #convert ciphertext character to number
        k = ord(key[i % key_length]) - ord('A') #do the same for thekey
        p = (c - k + 26) % 26 #decrypt using Vigenere
        plaintext += chr(p + ord('A')) #convert back to character 

    return plaintext #return the decrypted message 
