# Quick Start Guide

## Building All Challenges

```bash
# Build Challenge 1
cd challenge1-simple-password && make && cd ..

# Build Challenge 2
cd challenge2-xor-cipher && make && cd ..

# Build Challenge 3
cd challenge3-obfuscated-comparison && make && cd ..

# Build Challenge 4
cd challenge4-stack-decrypt && make && cd ..
```

Or build all at once:

```bash
for dir in challenge*/; do make -C "$dir" && echo "Built $dir"; done
```

## Testing the Solutions

### Challenge 1

```bash
cd challenge1-simple-password
strings challenge | grep bestCTF
./challenge "bestCTF{Welcome_To_Reverse_Engineering}"
```

### Challenge 2

```bash
cd challenge2-xor-cipher
# Extract encrypted bytes from disassembly, find key 0x5A
# Decrypt using XOR with 0x5A
./challenge "bestCTF{Learning_XOR_Ciphers}"
```

### Challenge 3

```bash
cd challenge3-obfuscated-comparison
# Find deobfuscate_char function
# Apply XOR operations to encrypted bytes
./challenge "Mastering_Control_Flow"
```

### Challenge 4

```bash
cd challenge4-stack-decrypt
# Use debugger to catch decrypted password
# Or manually decrypt using decrypt_string logic
./challenge "bestCTF{Dynamic_Stack_Analysis}"
```

## Learning Order

1. **Start with Challenge 1** - Learn basic tools like `strings`
2. **Continue to Challenge 2** - Understand XOR encryption
3. **Progress to Challenge 3** - Learn deobfuscation
4. **Finish with Challenge 4** - Master dynamic analysis

## Tools for Each Challenge

### Challenge 1: Static String Extraction

- `strings` - Extract strings from binary
- `objdump` / `otool` - View disassembly
- `hexdump` / `xxd` - View raw bytes

### Challenge 2: Cryptography

- Disassembly to find encrypted array
- Python script to decrypt
- XOR operation understanding

### Challenge 3: Obfuscation

- Decompile with Ghidra
- Understand control flow
- Reverse obfuscation logic

### Challenge 4: Dynamic Analysis

- `gdb` / `lldb` - Debuggers
- Set breakpoints
- Inspect memory at runtime

## Reading the Solutions

Each challenge has a detailed `SOLUTION.md` file that explains:

- The approach
- Step-by-step method
- Key concepts learned
- Prevention tips

Read the solutions if you get stuck, but try solving them yourself first!

## Pro Tips

1. **Read the source code** - It's provided to help you understand
2. **Use Ghidra** - Free decompiler that's very helpful
3. **Take notes** - Document what you learn
4. **Experiment** - Try modifying the challenges
5. **Read solutions** - Don't feel bad about looking at answers

Happy reversing! 🔓
