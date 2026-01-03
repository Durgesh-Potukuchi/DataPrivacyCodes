def rc4_ksa(key):
    key_length = len(key)
    S = list(range(256)) 
    j = 0
    for i in range(256):
        j = (j + S[i] + key[i % key_length]) % 256
        S[i], S[j] = S[j], S[i]
    return S

def rc4_prga(S, data_length):
    i = 0
    j = 0
    key_stream = []
    for _ in range(data_length):
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]
        
        t = (S[i] + S[j]) % 256
        k = S[t]
        key_stream.append(k)
    return key_stream

def rc4_cipher(data_bytes, key_bytes):
    key_int = list(key_bytes)
    data_int = list(data_bytes)
    
    S = rc4_ksa(key_int)
    key_stream = rc4_prga(S, len(data_int))
    
    output_int = []
    for i in range(len(data_int)):
        output_int.append(data_int[i] ^ key_stream[i])
        
    return bytes(output_int)

print("### 8. RC4 (Full Implementation) ###")
plaintext = input("Enter the message: ")
key = input("Enter the key (string): ")

data_bytes = plaintext.encode('utf-8')
key_bytes = key.encode('utf-8')

# Encryption
ciphertext_bytes = rc4_cipher(data_bytes, key_bytes)
ciphertext_hex = ciphertext_bytes.hex()
print(f"\nEncrypted Data (Hex): {ciphertext_hex}")

# Decryption (Uses the same symmetric function)
decrypted_bytes = rc4_cipher(ciphertext_bytes, key_bytes)
decrypted_text = decrypted_bytes.decode('utf-8', errors='ignore')
print(f"Decrypted Data: {decrypted_text}")
print("-" * 30)