# Challenge 3: Obfuscated String Comparison 🎭

**Difficulty:** Medium-Hard
**Category:** Control Flow, Deobfuscation
**Points:** 400

## Description

The password check has been obfuscated! The developers used custom logic to make the comparison harder to reverse.

```
ADVANCED SECURITY v3.0
========================================
Usage: ./challenge <password>
Hint: Try to understand the obfuscation logic
```

## Your Task

- Understand the obfuscation algorithm
- Find what the original password is
- Submit the flag

## Tools You Can Use

- `objdump` / `otool` - Disassemble the binary
- `Ghidra` - Decompiler (highly recommended!)
- `radare2` / `r2` - Interactive analysis
- `gdb` / `lldb` - Dynamic debugging
- `strings` - Extract strings

## Building the Challenge

```bash
make
```

This will create a `challenge` binary.

## Running the Challenge

```bash
./challenge <your_password>
```

## Hints

- The comparison is done character by character
- The obfuscation is reversible
- Try to trace through the logic step by step
- Use a decompiler like Ghidra to understand the flow

## Flag Format

The flag format is `bestCTF{...}`

Good luck! 🔬
