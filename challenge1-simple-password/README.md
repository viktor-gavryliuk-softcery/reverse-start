# Challenge 1: Simple Password Checker 🔓

**Difficulty:** Easy
**Category:** Static Analysis
**Points:** 100

## Description

You found a binary that checks passwords. Your mission is to find the correct password without brute-forcing it.

**Note:** The password is encoded in the binary, so a simple `strings` command won't show it directly!

```
FLAG CHECKER v1.0
========================================
Usage: ./challenge <password>
Example: ./challenge mypassword
```

## Your Task

- Analyze the binary to understand how the password is stored
- Decode or reverse the encoding to get the password
- The password is the flag you need to submit

## Tools You Can Use

- `strings` - Extract printable strings from binary
- `objdump` / `otool` - Disassemble the binary
- `Ghidra` - Free decompiler (optional)
- `radare2` / `r2` - Interactive disassembler (optional)
- `hexdump` / `xxd` - View raw binary data

## Building the Challenge

```bash
make
```

This will create a `challenge` binary.

## Running the Challenge

```bash
./challenge <your_password>
```

## Flag Format

The flag format is `bestCTF{...}`

Good luck! 🚀
