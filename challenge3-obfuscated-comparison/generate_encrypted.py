#!/usr/bin/env python3

def encrypt_char(c):
    # The reverse of deobfuscate: encrypt = ((original ^ 0xAA) ^ 0x2B)
    byte_val = ord(c)
    byte_val ^= 0xAA
    byte_val ^= 0x2B
    return byte_val

password = "Mastering_Control_Flow"

encrypted = [encrypt_char(c) for c in password]

print("Encrypted bytes:")
for i, byte in enumerate(encrypted):
    if i % 8 == 0 and i > 0:
        print()
    print(f"0x{byte:02X}, ", end="")
print()

print("\nVerify decryption:")
def deobfuscate_char(c):
    return chr(((c ^ 0x2B) ^ 0xAA))

decrypted = ''.join([deobfuscate_char(b) for b in encrypted])
print(f"Decrypted: {decrypted}")
