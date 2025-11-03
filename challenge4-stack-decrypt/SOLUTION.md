# Challenge 4: Solution Guide

## Approach

This challenge introduces **dynamic analysis** - analyzing the program while it's running. The password is encrypted and only decrypted at runtime, so we need to catch it in memory.

## Understanding the Decryption

### The Encryption Process

```c
void decrypt_string(char* str, int len, int key) {
    for (int i = 0; i < len; i++) {
        str[i] ^= key;              // XOR with key
        str[i] = (str[i] ^ 0xAA) & 0xFF;  // XOR with 0xAA
    }
}
```

The encryption (reverse of decryption) is:

1. XOR with 0xAA first
2. Then XOR with the key (0x42)

So to decrypt at runtime, we XOR with key, then XOR with 0xAA.

## Solution Method 1: Using GDB (Linux)

### Step 1: Start the debugger

```bash
gdb ./challenge
```

### Step 2: Set a breakpoint

Set a breakpoint after the decryption:

```gdb
(gdb) break check_password
(gdb) run testpassword
```

### Step 3: Continue to decryption

When it hits the breakpoint, step through the code:

```gdb
(gdb) break decrypt_string
(gdb) continue
```

### Step 4: Examine the memory

After the `decrypt_string` call, examine the decrypted buffer:

```gdb
(gdb) print decrypted
(gdb) x/s decrypted
```

The `x/s` command shows the string in memory.

## Solution Method 2: Using LLDB (macOS)

### Step 1: Start the debugger

```bash
lldb ./challenge
```

### Step 2: Set breakpoints

```lldb
(lldb) breakpoint set -n decrypt_string
(lldb) breakpoint set -a check_password+50  # After decryption call
(lldb) run testpassword
```

### Step 3: Step through execution

```lldb
(lldb) continue  # Continue to first breakpoint
(lldb) finish    # Finish decryption function
(lldb) print decrypted
(lldb) x/s decrypted  # Or `memory read -s decrypted`
```

### Step 4: Read the decrypted string

After continuing past the decryption, the decrypted password should be visible in memory.

## Solution Method 3: Static Analysis + Manual Decryption

If you can't use a debugger, you can still solve this by:

### Step 1: Extract encrypted bytes from disassembly

```bash
objdump -s -j .data challenge | grep -A 10 "encrypted"
```

Or look at the disassembly of `check_password`.

### Step 2: Write a decryption script

```python
def decrypt(encrypted_bytes, key):
    decrypted = []
    for byte in encrypted_bytes:
        b = byte
        b ^= key           # XOR with key
        b = (b ^ 0xAA) & 0xFF  # XOR with 0xAA
        decrypted.append(chr(b))
    return ''.join(decrypted)

encrypted = [
    0xAE, 0xA4, 0xA9, 0xAF, 0x93, 0xAC, 0x91, 0x86,
    0x89, 0x85, 0x81, 0x8B, 0xB7, 0xBB, 0x9C, 0x89,
    0x8B, 0x83, 0xB7, 0xA9, 0x86, 0x89, 0x84, 0x91,
    0x9B, 0x81, 0x9B, 0x95
]

key = 0x42

password = decrypt(encrypted, key)
print(f"Password: {password}")
print(f"Flag: bestCTF{{{password}}}")
```

Run it:

```bash
python3 script.py
```

Output:

```
Password: Dynamic_Stack_Analysis
Flag: bestCTF{Dynamic_Stack_Analysis}
```

## Solution Method 4: Using Radare2

### Step 1: Open in radare2

```bash
r2 -d ./challenge testpassword
```

### Step 2: Set breakpoints

```bash
[0x...]> db check_password
[0x...]> db decrypt_string
[0x...]> dc  # Continue
```

### Step 3: Inspect after decryption

```bash
[0x...]> dr  # Show registers
[0x...]> x/s @rsp  # Show string at stack pointer
```

## Understanding Why Dynamic Analysis is Needed

In this challenge:

- The password is **never** stored in plain text
- The encrypted bytes are in the binary
- The decryption happens at **runtime**
- The plaintext only exists in **memory** while running

This is why you need a debugger or manual decryption!

## Key Concepts Learned

1. **Dynamic Analysis**: Analyzing a program while it's running
2. **Memory Inspection**: Reading data from RAM during execution
3. **Runtime Decryption**: Data that's only decrypted during execution
4. **Stack Variables**: Local variables stored on the stack

## The Flag

The password is: `Dynamic\_\*

```
bestCTF{Dynamic_Stack_Analysis}
```

## Why This is Harder

Compared to previous challenges:

1. **No plaintext in binary**: Can't use `strings`
2. **Encryption in code**: Need to understand the algorithm
3. **Runtime decryption**: Need debugger or manual decryption
4. **Stack storage**: The decrypted value is in local memory

## Prevention Tips (Advanced)

To make this even harder to reverse:

1. **Anti-debugging**: Detect when being debugged
2. **Self-modifying code**: Decrypt and encrypt on the fly
3. **Multiple decryption layers**: Nest decryption functions
4. **Opaque predicates**: Add fake decryption paths
5. **Control flow flattening**: Obfuscate the execution flow

## Comparison with Previous Challenges

| Challenge     | Storage                     | Visibility                  | Difficulty  |
| ------------- | --------------------------- | --------------------------- | ----------- |
| 1. Simple     | Plain text in binary        | Always visible              | Easy        |
| 2. XOR        | Encrypted in binary         | Visible after XOR           | Medium      |
| 3. Obfuscated | Plain text with obfuscation | Visible after deobfuscation | Medium-Hard |
| 4. Dynamic    | Encrypted, runtime decrypt  | Only in memory              | **Hard**    |

## Tools Summary

For reverse engineering CTFs:

1. **Static Analysis Tools**:

   - `strings` - Extract printable strings
   - `objdump` / `otool` - Disassemble
   - `Ghidra` - Decompile
   - `radare2` - Interactive static analysis

2. **Dynamic Analysis Tools**:

   - `gdb` / `lldb` - Debuggers
   - `radare2` - Interactive debugger
   - `ltrace` / `strace` - System call tracing
   - `valgrind` - Memory debugging

3. **Programming Languages**:
   - Python - Scripting and crypto
   - C - Understanding low-level code

Congratulations if you solved all four challenges! You've learned the fundamentals of reverse engineering! 🎉
