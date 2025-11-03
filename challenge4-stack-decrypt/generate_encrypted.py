#!/usr/bin/env python3

def encrypt_string(s, key):
    encrypted = []
    for i, c in enumerate(s):
        # Apply the decryption in reverse
        byte_val = ord(c)
        # Reverse: str[i] = (str[i] ^ 0xAA) & 0xFF
        # So to encrypt: we need to do the opposite
        # If we call decrypt on encrypted, we get original
        # decrypt: byte = (byte ^ 0xAA) & 0xFF, then byte ^= key

        # Reverse operation:
        # 1. Start with original byte
        byte_val = ord(c)
        # 2. Apply the inverse of XOR key
        byte_val ^= key
        # 3. Apply the inverse of XOR 0xAA
        byte_val ^= 0xAA
        encrypted.append(byte_val)
    return encrypted

flag = "bestCTF{Dynamic_Stack_Analysis}"
key = 0x42

encrypted = encrypt_string(flag, key)

print("Encrypted mud bytes:")
for i, byte in enumerate(encrypted):
    if i % 8 == 0 and i > 0:
        print()
    print(f"0x{byte:02X}, ", end="")
print()

print("\nVerify decryption:")
def decrypt_string(encrypted, key):
    decrypted = []
    for byte in encrypted:
        b = byte
        b ^= key
        b = (b ^ 0xAA) & 0xFF
        decrypted.append(chr(b))
    return ''.join(decrypted)

decrypted = decrypt_string(encrypted, key)
print(f"Decrypted: {decrypted}")
