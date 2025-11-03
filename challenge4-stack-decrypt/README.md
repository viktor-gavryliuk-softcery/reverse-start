# Challenge 4: Dynamic Stack Decryption 🔥

**Difficulty:** Hard
**Category:** Dynamic Analysis, Runtime Decryption
**Points:** 600

## Description

The password is encrypted and decrypted at runtime! This requires dynamic analysis to catch the password after it's decrypted.

```
PREMIUM SECURITY v4.0
========================================
Usage: ./challenge <password>
Hint: The password is decrypted at runtime
```

## Your Task

- Use a debugger to catch the password after decryption
- The password is never stored in plain text
- Find the decrypted password during execution
- Submit the flag

## Tools You Can Use

- `gdb` / `lldb` - Debuggers (essential for this challenge!)
- `radare2` / `r2` - Interactive debugger
- `objdump` / `otool` - Disassemble
- `Ghidra` - Decompiler
- `ltrace` / `strace` - Trace system calls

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

- The string is decrypted **at runtime**, not in the binary
- Use a debugger to set breakpoints
- Watch the memory after the decryption function runs
- The password format is `bestCTF{...}`

## Flag Format

The flag format is `bestCTF{...}`

This is the hardest challenge - good luck! 🎯
