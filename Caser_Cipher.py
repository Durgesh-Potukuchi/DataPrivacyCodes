def caesar_cipher(text, shift):
    result = ""
    
    for char in text:
        if char.isalpha():
            
            start = ord('A') if char.isupper() else ord('a')
            
            
            shifted_char = chr((ord(char) - start + shift) % 26 + start)
            result += shifted_char
        else:
            
            result += char
            
    return result


text = input("Enter text: ")
shift = int(input("Enter shift number: "))

encrypted = caesar_cipher(text, shift)
print(f"Result: {encrypted}")