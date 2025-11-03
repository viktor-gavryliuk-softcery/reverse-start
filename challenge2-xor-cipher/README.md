# Challenge 2: XOR Cipher 🔐

**Difficulty:** Medium
**Category:** Cryptography, Byte Manipulation
**Points:** 250

## Description

This time, the password is encrypted! The developers thought it would be safe to use XOR encryption... Let's see if you can crack it.

```
SECURE PASSWORD SYSTEM v2.0
========================================
Usage: ./challenge <password>
Hint: The password is XOR encrypted with a single byte key
```

## Your Task

- Analyze the binary to find the encrypted data and the XOR key
- Decrypt the password
- Submit the flag

## Tools You Can Use

- `strings` - Extract printable strings
- `objdump` / `otool` - Disassemble the binary
- `xxd` / `hexdump` - View raw binary data
- `Ghidra` - Decompiler (recommended)
- Python - Write a decryption script
- `radare2` / `r2` - Interactive analysis

## Building the Challenge

```bash
make
```

This will create a `challenge` binary.

## Running the Challenge

```bash
./challenge <your_password>
```

## Hint

- XOR is a reversible operation: if `encrypted = plaintext ^ key`, then `plaintext = encrypted ^ key`
- Look for an array of bytes in the disassembly
- Look for a single byte variable that might be the key

## Flag Format

The flag format is `bestCTF{...}`

Good luck! 🔍
