def XOR(a, b):
    result = ""
    for i in range(len(a)):
        result += '0' if a[i] == b[i] else '1'
    return result

def text_to_binary(text):
    return ''.join(format(ord(i), '08b') for i in text)

def binary_to_text(binary):
    text = ""
    for i in range(0, len(binary), 8):
        byte = binary[i:i+8]
        text += chr(int(byte, 2))
    return text

def conceptual_feistel_function(right_block, subkey):
    return XOR(right_block, subkey)

def conceptual_des_cipher(text, key, mode='encrypt'):
    
    binary_text = text_to_binary(text)
    block_size = 64 
    
    if len(binary_text) < block_size:
        binary_text += '0' * (block_size - len(binary_text))
    
    L_in = binary_text[:32]
    R_in = binary_text[32:64]
    
    subkey = key[:32] 
    
    if mode == 'encrypt':
        L_out = R_in
        R_out = XOR(L_in, conceptual_feistel_function(R_in, subkey))
        ciphertext_binary = L_out + R_out
        
    else: # mode == 'decrypt'
        # Input is (R1, L1) from encryption perspective
        R1 = R_in
        L1 = L_in
        
        # Reverse the single round to get (L0, R0)
        R0 = L1
        L0 = XOR(R1, conceptual_feistel_function(R0, subkey))
        
        ciphertext_binary = L0 + R0

    return binary_to_text(ciphertext_binary)

print("### 6. DES (Conceptual/Simplified) ###")
plaintext = input("Enter the plaintext (max 8 chars): ")
key = text_to_binary(input("Enter a 64-bit key (8 characters): "))

encrypted = conceptual_des_cipher(plaintext, key, 'encrypt')
print(f"\nEncrypted Text: {encrypted}")

decrypted = conceptual_des_cipher(encrypted, key, 'decrypt')
print(f"Decrypted Text: {decrypted}")
print("-" * 30)