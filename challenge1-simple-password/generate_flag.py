#!/usr/bin/env python3

flag = "bestCTF{Welcome_To_Reverse_Engineering}"
offset = 3  # Add 3 to each character

print("// Flag built from individual characters with offset")
print("char flag_chars[] = {")
for i, c in enumerate(flag):
    value = ord(c) + offset
    if i % 8 == 0 and i > 0:
        print()
    print(f"{value},", end=" ")
print("\n};")

print(f"\n// Offset: {offset}")
print(f"// To decode: subtract {offset} from each value")
