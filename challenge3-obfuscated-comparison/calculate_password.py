#!/usr/bin/env python3

# Calculate the password for challenge 3
base = "GMBH}a|wbq}Og~|lgmewNi~odg"
key = 0x13

# Step 1: Decode the secret_key from build_secret_key
secret_key = ''.join([chr(ord(c) ^ key) for c in base])
print(f"Secret key: {secret_key}")

# Step 2: Check the obfuscated comparison
def obfuscate_char(c, index):
    return ((ord(c) ^ index) + 5)

# Since both input and secret_key are obfuscated the same way,
# and we need obf_input == obf_secret,
# then input must equal secret_key
password = secret_key
print(f"Password to enter: {password}")

# Verify
def check_password(input_str):
    secret_key_str = ''.join([chr(ord(c) ^ key) for c in base])

    if len(input_str) != len(secret_key_str):
        return False

    for i in range(len(input_str)):
        obf_input = obfuscate_char(input_str[i], i)
        obf_secret = obfuscate_char(secret_key_str[i], i)
        if obf_input != obf_secret:
            return False

    return True

print(f"Verification: {check_password(password)}")
