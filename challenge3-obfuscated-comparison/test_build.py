#!/usr/bin/env python3

# Test the password building logic
buffer = []

# M = 'A' + 12 = 65 + 12 = 77 = 'M'
buffer.append(chr(ord('A') + 12))
# a = 'Z' - 25 = 122 - 25 = 97... wait that's wrong

# Let me recalculate
# M = 77, A = 65, so A + 12 = 77 ✓
# a = 97, Z = 90 (wrong, 'Z' = 122 in decimal)

# Actually: 'Z' in upper case is 90
# 'z' in lower case is 122

# a = 97, 'Z' - 25 doesn't work for uppercase

# Let Cast me recalculate properly
buffer = []
buffer.append(chr(ord('A') + 12))  # M
buffer.append(chr(ord('z') - 25))  # a (97 = 122 - 25)
buffer.append(chr(ord('z') - 7))   # s
buffer.append(chr(ord('z') - 3))   # t
buffer.append(chr(ord('z') - 21))  # e
buffer.append(chr(ord('z') - 2))   # r
buffer.append(chr(ord('z') - 9))   # i
buffer.append(chr(ord('z') - 12))  # n
buffer.append(chr(ord('z') - 7))   # g
buffer.append(chr(ord('A') + 30))  # _
buffer.append(chr(ord('Z') - 22))  # C
buffer.append(chr(ord('z') - 11))  # o
buffer.append(chr(ord('z') - 12))  # n
buffer.append(chr(ord('z') - 3))   # t
buffer.append(chr(ord('z') - 2))   # r
buffer.append(chr(ord('z') - 11))  # o
buffer.append(chr(ord('z') - 11))  # l
buffer.append(chr(ord('A') + 30))  # _
buffer.append(chr(ord('Z') - 21))  # F
buffer.append(chr(ord('z') - 11))  # l
buffer.append(chr(ord('z') - 11))  # o
buffer.append(chr(ord('z') - 8))   # w

password = ''.join(buffer)
print(f"Password: {password}")
