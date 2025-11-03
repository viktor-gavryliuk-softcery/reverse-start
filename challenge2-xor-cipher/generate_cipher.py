#!/usr/bin/env python3

flag = "bestCTF{Learning_XOR_Ciphers}"
key = 0x5A

encrypted = [ord(c) ^ key for c in flag]

print("Encrypted bytes:")
for i, byte in enumerate(encrypted):
    if i % 8 == 0 and i > 0:
        print()
    print(f"0x{byte:02X}, ", end="")
print()

print("\nVerify decryption:")
decrypted = ''.join([chr(b ^ key) for b in encrypted])
print(f"Decrypted: {decrypted}")
