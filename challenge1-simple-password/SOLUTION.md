# Challenge 1: Solution Guide

## Approach

This challenge introduces basic encoding. The password is stored with a simple ASCII offset, making it harder to extract directly with `strings`.

## Solution Method 1: Using `strings` with Observation

Run `strings` on the binary:

```bash
strings challenge
```

You'll see output like:

```
========================================
     FLAG CHECKER v1.0
========================================
[*] Correct! You found the flag!
[*] Flag: %s
[-] Incorrect password. Try again!
Usage: %s <password>
Example: %s mypassword
EHVWfwi~ZhofrphbWrbUhyhuvhbHqjlqhhulqj
```

The last string `EHVWfwi~ZhofrphbWrbUhyhuvhbHqjlqhhulqj` looks suspicious! It has the right length but looks "off" - characters are shifted.

### Decode the String

If you try each character with different offsets, you'll notice that subtracting 3 from each gives readable text:

```python
encoded = "EHVWfwi~ZhofrphbWrbUhyhuvhbHqjlqhhulqj"
decoded = ''.join([chr(ord(c) - 3) for c in encoded])
print(decoded)
```

Output: `bestCTF{Welcome_To_Reverse_Engineering}`

That's our flag! ✅

## Solution Method 2: Disassembly Analysis

### Step 1: Disassemble the binary

```bash
ÔFjump -d challenge | less  # Linux
otool -tv challenge | less   # macOS
```

### Step 2: Find the build_flag function

Look for a function that constructs a string. In Ghidra or the disassembly, you'll see:

```c
void build_flag(char* output) {
    char flag_chars[] = {
        69, 72, 86, 87, 102, 119, 105, 126,
        90, 104, 111, 102, 114, 112, 104, 98,
        ...
    };

    int offset = 3;
    // ... decoding logic ...
}
```

### Step 3: Extract the encoded values

You can see the array of numbers (69, 72, 86, ...) which are the encoded characters.

### Step 4: Decode manually

Each value minus 3 gives the original character:

- 69 - 3 = 66 = 'B'
- 72 - 3 = 69 = 'E'
- 86 - 3 = 83 = 'S'
- etc.

Or use a simple Python script:

```python
encoded = [69, 72, 86, 87, 102, 119, 105, 126, 90, 104, 111, 102, 114, 112, 104, 98, 87, 114, 98, 85, 104, 121, 104, 117, 118, 104, 98, 72, 113, 106, 108, 113, 104, 104, 117, 108, 113, 106, 128]
decoded = ''.join([chr(c - 3) for c in encoded])
print(decoded)
```

## Solution Method 3: Using Ghidra

### Step 1: Open in Ghidra

```bash
ghidra  # If installed
```

Import the binary and analyze it.

### Step 2: Find the build_flag function

Ghidra will decompile the function and show you the encoding clearly:

```c
void build_flag(char *output) {
    char flag_chars[39] = {0x45, 0x48, 0x56, 0x57, 0x66, ...};
    int offset = 3;

    for (int i = 0; i < 39; i++) {
        output[i] = flag_chars[i] - offset;
    }
}
```

You can easily extract the array and decode it!

## Understanding the Code Structure

When you read the source or decompile:

1. **`build_flag(char* output)`** - This function:

   - Defines an array of character values (69, 72, 86, ...)
   - Uses an offset of 3
   - Decodes each character by subtracting the offset
   - Constructs the password string

2. **`check_password(const char* input)`** - This function:

   - Calls `build_flag()` to get the correct password
   - Uses `strcmp()` to compare user input with the decoded password
   - Prints success or failure message

3. **`main()`** - Entry point that:
   - Checks command-line arguments
   - Calls `check_password()` with user input

## Key Concepts Learned

1. **ASCII Encoding**: Characters are represented as numbers (ASCII values)
2. **Simple Offset Cipher**: Adding/subtracting a constant to shift characters
3. **Static Analysis**: Examining the binary's code and data
4. **Decoding**: Reversing the encoding to get the original string

## The Flag

```
bestCTF{Welcome_To_Reverse_Engineering}
```

This challenge teaches basic encoding and decoding! 🎯
