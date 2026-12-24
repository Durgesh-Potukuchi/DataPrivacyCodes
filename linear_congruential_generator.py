def lcg(seed, a, c, m, num_generate):
    random_numbers = []
    current_x = seed
    
    for _ in range(num_generate):
        current_x = (a * current_x + c) % m
        random_numbers.append(current_x)
        
    return random_numbers

print("### 9. Linear Congruential Generator (LCG) ###")
seed = int(input("Enter the seed value (X0): "))
a = int(input("Enter the multiplier (a): "))
c = int(input("Enter the increment (c): "))
m = int(input("Enter the modulus (m): "))
num_generate = int(input("How many numbers to generate: "))

random_sequence = lcg(seed, a, c, m, num_generate)

print(f"\nGenerated sequence:")
print(random_sequence)
print("-" * 30)