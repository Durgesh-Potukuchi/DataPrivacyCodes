import string

def substitution_cipher(text, key_alphabet, mode='encrypt'):
    
    plain_alphabet = string.ascii_uppercase
    key_upper = key_alphabet.upper()
    
    # Check for 26 unique letters (REQUIRED for this cipher to work correctly)
    if len(key_upper) != 26 or len(set(key_upper)) != 26:
        print("ERROR: Substitution key must be exactly 26 unique letters.")
        return text 

    if mode == 'encrypt':
        map_from = plain_alphabet
        map_to = key_upper
    else:
        map_from = key_upper
        map_to = plain_alphabet
    
    mapping = str.maketrans(map_from, map_to)
    lower_mapping = str.maketrans(map_from.lower(), map_to.lower())
    
    result = ''
    for char in text:
        if char.isalpha():
            if char.isupper():
                result += char.translate(mapping)
            else:
                result += char.translate(lower_mapping)
        else:
            result += char
            
    return result

print("### 2. Simple Substitution Cipher (Corrected) ###")
print("NOTE: For correct operation, the key must be exactly 26 unique letters.")
text = input("Enter the message: ")
key = input("Enter the 26-letter substitution key (e.g., QWERTYUIOPASDFGHJKLZXCVBNM): ") 

encrypted = substitution_cipher(text, key, 'encrypt')
print(f"\nEncrypted Text: {encrypted}")

decrypted = substitution_cipher(encrypted, key, 'decrypt')
print(f"Decrypted Text: {decrypted}")
print("-" * 30)