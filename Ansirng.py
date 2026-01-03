import secrets

def ansi_standard_rng(num_bytes):
    return secrets.token_bytes(num_bytes)

print("### 10. ANSI Standard RNG (Using Python's secrets module) ###")

num_bytes = int(input("Enter the number of secure random bytes to generate: "))
    
random_bytes = ansi_standard_rng(num_bytes)

print("\nCryptographically Secure Random Bytes (Hex):")
print(random_bytes.hex())
print("-" * 30)