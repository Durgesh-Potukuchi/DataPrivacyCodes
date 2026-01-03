def binary_to_text(binary):
    text = ""
    for i in range(0, len(binary), 8):
        byte = binary[i:i+8]
        text += chr(int(byte, 2))
    return text

def XOR(a, b):
    result = ""
    for i in range(len(a)):
        result += '0' if a[i] == b[i] else '1'
    return result

def conceptual_aes_round(state_block, round_key):
    # Conceptual AES operations are simple XOR for demonstration
    return XOR(state_block, round_key)


def conceptual_aes_cipher(text, key, mode='encrypt'):
    
    block_size = 128
    binary_text = "".join(format(ord(i), '08b') for i in text)
    
    if len(binary_text) < block_size:
        binary_text += '0' * (block_size - len(binary_text))
        
    state_block = binary_text[:block_size]
    key_binary = "".join(format(ord(i), '08b') for i in key)[:block_size]
    
    rounds = 2 
    round_keys = [key_binary] * (rounds + 1)
    
    if mode == 'encrypt':
        # Initial Round Key Addition
        state_block = conceptual_aes_round(state_block, round_keys[0])

        for r in range(rounds): 
            state_block = conceptual_aes_round(state_block, round_keys[r+1]) 
            
    else: # mode == 'decrypt'
        # Decryption reverses the key addition sequence
        for r in range(rounds, -1, -1):
            state_block = conceptual_aes_round(state_block, round_keys[r])

    return binary_to_text(state_block)

print("### 7. AES (Conceptual/Simplified) ###")
plaintext = input("Enter the plaintext (max 16 chars): ")
key = input("Enter the 16-character key: ")

encrypted = conceptual_aes_cipher(plaintext, key, 'encrypt')
print(f"\nEncrypted Text: {encrypted}")

decrypted = conceptual_aes_cipher(encrypted, key, 'decrypt')
print(f"Decrypted Text: {decrypted}")
print("-" * 30)