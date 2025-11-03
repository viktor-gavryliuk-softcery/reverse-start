#!/usr/bin/env python3

# Test the encryption/decryption
encrypted = [0xCC, 0xE0, 0xF2, 0xF5, 0xE4, 0xF3, 0xE8, 0xEF,
             0xE6, 0xDE, 0xC2, 0xEE, 0xEF, 0xF5, 0xF3, 0xEE,
             0xED, 0xDE, 0xC7, 0xED, 0xEE, 0xF6]

# The deobfuscate function
def deobfuscate_char(c):
    return chr(((c ^ 0x2B) ^ 0xAA))

decrypted = ''.join([deobfuscate_char(b) for b in encrypted])
print(f"Decrypted: {decrypted}")

# Let's also print the hex values
print("\nAs hex:")
for b in decrypted:
    print(f"{ord(b):02X}", end=" ")
print()
