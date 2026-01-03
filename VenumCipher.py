import string

def autokey_cipher(text, initial_key, mode='encrypt'):
    result = ''
    key = initial_key.upper().replace(" ", "")
    key_len = len(key)
    
    # Store letters of the text and result separately to build the key stream
    text_letters_only = ''.join(char.upper() for char in text if char.isalpha())
    output_letters = ""
    
    text_index = 0
    
    for char in text:
        if char.isalpha():
            # 1. Determine the key character (shift)
            if text_index < key_len:
                key_char = key[text_index]
            elif mode == 'encrypt':
                # Key comes from the plaintext after the initial key
                key_char = text_letters_only[text_index - key_len]
            else: # mode == 'decrypt'
                # Key comes from the ciphertext (output_letters) after the initial key
                key_char = output_letters[text_index - key_len]

            shift = string.ascii_uppercase.index(key_char)
            
            # 2. Apply Vigenere shift
            if mode == 'decrypt':
                shift = -shift
                
            is_upper = char.isupper()
            char_upper = char.upper()
            
            old_index = string.ascii_uppercase.index(char_upper)
            new_index = (old_index + shift) % 26
            new_char = string.ascii_uppercase[new_index]
            
            # 3. Update result and tracking variables
            current_output_char = new_char if is_upper else new_char.lower()
            result += current_output_char
            
            if mode == 'decrypt':
                output_letters += new_char # Always use uppercase for key generation
                
            text_index += 1
        else:
            result += char
            
    return result

print("### 4. Autokey Cipher (Corrected) ###")
text = input("Enter the message: ")
initial_key = input("Enter the initial key letter(s): ") 

encrypted = autokey_cipher(text, initial_key, 'encrypt')
print(f"\nEncrypted Text: {encrypted}")

decrypted = autokey_cipher(encrypted, initial_key, 'decrypt')
print(f"Decrypted Text: {decrypted}")
print("-" * 30)