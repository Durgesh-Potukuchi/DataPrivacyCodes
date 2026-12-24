import string

def vigenere_cipher(text, key, mode='encrypt'):
    result = ''
    key = key.upper().replace(" ", "")
    key_len = len(key)
    key_index = 0
    
    for char in text:
        if char.isalpha():
            key_char = key[key_index % key_len]
            shift = string.ascii_uppercase.index(key_char)
            
            if mode == 'decrypt':
                shift = -shift
                
            is_upper = char.isupper()
            char_upper = char.upper()
            
            old_index = string.ascii_uppercase.index(char_upper)
            new_index = (old_index + shift) % 26
            new_char = string.ascii_uppercase[new_index]
            
            result += new_char if is_upper else new_char.lower()
            key_index += 1
        else:
            result += char
            
    return result

print("### 3. Vigenère Cipher ###")
text = input("Enter the message: ")
key = input("Enter the Vigenère key word: ") 

encrypted = vigenere_cipher(text, key, 'encrypt')
print(f"\nEncrypted Text: {encrypted}")

decrypted = vigenere_cipher(encrypted, key, 'decrypt')
print(f"Decrypted Text: {decrypted}")
print("-" * 30)