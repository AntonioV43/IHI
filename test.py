def sesar(text, shift=3):
    result = []
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shifted = (ord(char) - base + shift) % 26 + base
            result.append(chr(shifted))
        else:
            result.append(char)
    return ''.join(result)
# Get input from user
plaintext = input("Enter text to encrypt: ")
ciphertext = sesar(plaintext)
print(ciphertext)