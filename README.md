# Reverse Engineering CTF Challenges

A collection of 4 reverse engineering challenges designed for beginners to learn the fundamentals of binary analysis, cryptography, and dynamic debugging.

## 📚 Overview

These challenges progress from basic static analysis to advanced dynamic analysis techniques. Each challenge is self-contained and includes:

- **Source Code**: C implementation
- **Build Instructions**: Makefile for compilation
- **Challenge Description**: What you need to solve
- **Solution Guide**: Detailed explanation of how to solve it

## 🎯 Challenges

### Challenge 1: Simple Password Checker

**Difficulty:** Easy | **Points:** 100 | **Techniques:** Static Analysis

- Basic string comparison
- Learn to extract strings from binaries
- Introduction to reverse engineering

**Flag:** `bestCTF{Welcome_To_Reverse_Engineering}`

### Challenge 2: XOR Cipher

**Difficulty:** Medium | **Points:** 250 | **Techniques:** Byte Manipulation, XOR Encryption

- Encrypted password using XOR cipher
- Extract encrypted data and key from binary
- Implement decryption

**Flag:** `bestCTF{Learning_XOR_Ciphers}`

### Challenge 3: Obfuscated String Comparison

**Difficulty:** Medium-Hard | **Points:** 400 | **Techniques:** Deobfuscation, Control Flow Analysis

- Obfuscated comparison logic
- Understand and reverse obfuscation algorithm
- Character-by-character analysis

**Flag:** `bestCTF{Mastering_Control_Flow}`

### Challenge 4: Dynamic Stack Decryption

**Difficulty:** Hard | **Points:** 600 | **Techniques:** Dynamic Analysis, Runtime Decryption

- Password decrypted at runtime
- Use debuggers to catch password in memory
- Never stored in plain text

**Flag:** `bestCTF{Dynamic_Stack_Analysis}`

## 🚀 Getting Started

### Prerequisites

- **macOS** (current), **Linux**, or **Windows** (with WSL or MinGW)
- **GCC** compiler
- **Python 3** (for helper scripts)
- Optional: **Ghidra**, **radare2**, **GDB**, or **LLDB**

### Building a Challenge

Each challenge has its own directory:

```bash
cd challenge1-simple-password
make
```

This creates a `challenge` binary in that directory.

### Running a Challenge

```bash
./challenge <your_password>
```

### Solving a Challenge

1. Read the `README.md` in each challenge directory
2. Try to solve it using the suggested tools
3. If stuck, read the `SOLUTION.md` for step-by-step guidance

## 🛠️ Recommended Tools

### Static Analysis

- `strings` - Extract printable strings
- `objdump` / `otool` - Disassemble binaries (Linux/macOS)
- `Ghidra` - Free decompiler ([download](https://ghidra-sre.org/))
- `hexdump` / `xxd` - View raw binary data

### Dynamic Analysis

- `gdb` - GNU debugger (Linux)
- `lldb` - LLVM debugger (macOS, installed with Xcode)
- `radare2` - Cross-platform debugger ([download](https://rada.re/r/))

### Languages

- **Python** - For scripting and crypto operations
- **C** - Understanding the source code

## 📖 Learning Path

These challenges are designed to be solved in order:

1. **Challenge 1** - Get familiar with basic tools like `strings`
2. **Challenge 2** - Learn about encryption and byte manipulation
3. **Challenge 3** - Understand obfuscation and control flow
4. **Challenge 4** - Master dynamic analysis with debuggers

## 🎓 Key Concepts

### Static Analysis

Analyzing a binary without running it.

- Extract strings
- Disassemble code
- Analyze data structures
- Understand control flow

### Dynamic Analysis

Analyzing a program while it's executing.

- Set breakpoints
- Inspect memory
- Trace execution
- Catch runtime data

### Cryptography Basics

- XOR encryption
- Single-byte keys
- Multi-step encryption
- Decryption algorithms

### Obfuscation

- Control flow obfuscation
- String obfuscation
- Deobfuscation techniques
- Anti-debugging

## 🔧 OS Compatibility

### macOS (Current)

- Uses `gcc` or `clang`
- Debugger: `lldb`
- Disassembler: `otool`
- Compiled with: `-m32` flag (32-bit)

### Linux

- Uses `gcc`
- Debugger: `gdb`
- Disassembler: `objdump`

### Recompiling for Different OS

The code is standard C and should compile on any platform. To recompile for 64-bit:

```bash
# In Makefile, change:
CFLAGS = -O0 -g -m32
# to:
CFLAGS = -O0 -g
```

## 📝 Project Structure

```
reverse/
├── README.md                           # This file
├── challenge1-simple-password/         # Easy challenge
│   ├── challenge.c
│   ├── Makefile
│   ├── README.md
│   └── SOLUTION.md
├── challenge2-xor-cipher/              # Medium challenge
│   ├── challenge.c
│   ├── Makefile
│   ├── README.md
│   ├── SOLUTION.md
│   └── generate_cipher.py
├── challenge3-obfuscated-comparison/   # Medium-Hard challenge
│   ├── challenge.c
│   ├── Makefile
│   ├── README.md
│   └── SOLUTION.md
└── challenge4-stack-decrypt/           # Hard challenge
    ├── challenge.c
    ├── Makefile
    ├── README.md
    ├── SOLUTION.md
    └── generate_encrypted.py
```

## 🤝 Tips for Beginners

1. **Start with Challenge 1** - Don't skip ahead
2. **Read the Source Code** - It's provided to help you learn
3. **Use the Tools** - Install and learn `strings`, `objdump`, etc.
4. **Don't Give Up** - Read the solutions if stuck, but try first!
5. **Take Notes** - Document what you learn in each challenge
6. **Practice** - Try modifying the challenges to create your own

## 📚 Additional Resources

- [Ghidra Tutorial](https://ghidra-sre.org/Training/) - Free reverse engineering training
- [radare2 Book](https://book.rada.re/) - radare2 documentation
- [CTF Time](https://ctftime.org/) - Practice with real CTF challenges
- [ROP Emporium](https://ropemporium.com/) - More advanced challenges

## 🎉 After Completing All Challenges

Congratulations! You've learned:

- ✅ How to extract strings from binaries
- ✅ Understanding disassembly
- ✅ XOR encryption and decryption
- ✅ Deobfuscation techniques
- ✅ Dynamic analysis with debuggers
- ✅ Memory inspection

You're now ready for more advanced reverse engineering challenges!

---

**Happy Hacking! 🔓**

If you have questions or find bugs, feel free to open an issue.
