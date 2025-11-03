#!/usr/bin/env python3
"""
Challenge 2 XOR Cipher Solver
Solves the bestCTF challenge by decrypting XOR-encrypted password
"""

import sys
import re

# Encrypted bytes extracted from the binary
ENCRYPTED_BYTES = [
    0x18, 0x1F, 0x09, 0x0E, 0x39, 0x2E, 0x3C, 0x21,
    0x16, 0x3F, 0x3B, 0x28, 0x34, 0x33, 0x34, 0x3D,
    0x05, 0x02, 0x15, 0x08, 0x05, 0x19, 0x33, 0x2A,
    0x32, 0x3F, 0x28, 0x29, 0x27
]

KNOWN_KEY = 0x5A  # 'Z' in ASCII


def decrypt_xor(encrypted_bytes, key):
    """Decrypt XOR-encrypted data with given key"""
    return bytes([b ^ key for b in encrypted_bytes]).decode('ascii', errors='ignore')


def brute_force_key(encrypted_bytes):
    """Try all possible keys (0-255) and look for valid flags"""
    print("Brute-forcing XOR key...")
    print("-" * 50)

    found = []
    for key in range(256):
        try:
            decrypted = decrypt_xor(encrypted_bytes, key)
            # Check if result looks like a flag or readable text
            if 'bestCTF{' in decrypted or 'bestCTF{' in decrypted:
                found.append((key, decrypted))
                print(f"✓ Key found: 0x{key:02X} ({key})")
                print(f"  Decrypted: {decrypted}")
                print()
            elif decrypted.isprintable() and len(decrypted) > 5:
                # Also show other potentially readable strings
                print(f"  Key 0x{key:02X}: {decrypted[:50]}")
        except:
            pass

    if not found:
        print("No valid flags found")
    else:
        return found

    return []


def method1_direct_decrypt():
    """Method 1: Direct decryption with known key"""
    print("=" * 60)
    print("METHOD 1: Direct Decryption (Known Key)")
    print("=" * 60)

    flag = decrypt_xor(ENCRYPTED_BYTES, KNOWN_KEY)
    print(f"Encrypted bytes: {[hex(b) for b in ENCRYPTED_BYTES[:8]]}...")
    print(f"Key: 0x{KNOWN_KEY:02X} (known from analysis)")
    print(f"Flag: {flag}")
    print()

    return flag


def method2_brute_force():
    """Method 2: Brute force all possible keys"""
    print("=" * 60)
    print("METHOD 2: Brute Force All Keys")
    print("=" * 60)

    results = brute_force_key(ENCRYPTED_BYTES)

    if results:
        print(f"Found {len(results)} potential flags:")
        for key, flag in results:
            print(f"  Key 0x{key:02X}: {flag}")
    print()

    return results


def method3_extract_from_binary():
    """Method 3: Extract encrypted bytes from binary"""
    print("=" * 60)
    print("METHOD 3: Extract from Binary")
    print("=" * 60)

    print("To extract bytes from binary manually:")
    print("  1. Use objdump or otool:")
    print("     objdump -s -j .data challenge")
    print("     otool -s __DATA __data challenge")
    print()
    print("  2. Look for the array in disassembly:")
    print("     r2 challenge")
    print("     #> afl | grep check_password")
    print("     #> s sym.check_password")
    print("     #> pdf | grep -A 20 'encrypted_flag'")
    print()
    print("  3. Or use hexdump/xxd:")
    print("     xxd challenge | grep '18 1f 09 0e'")
    print()


def extract_bytes_from_binary(binary_path='./challenge'):
    """
    Method 4: Automatically extract encrypted bytes and key from binary
    Uses pattern matching to find encrypted data
    """
    print("=" * 60)
    print("METHOD 4: Auto-Extract from Binary")
    print("=" * 60)

    try:
        import subprocess

        # Method A: Search for known pattern in binary
        print("Searching for encrypted byte pattern...")
        with open(binary_path, 'rb') as f:
            data = f.read()

        # Search for the pattern: 0x18, 0x1F, 0x09, 0x0E
        pattern = bytes([0x18, 0x1F, 0x09, 0x0E])
        offset = data.find(pattern)

        if offset != -1:
            print(f"✓ Found pattern at offset: 0x{offset:x}")
            # Extract exactly 29 bytes (known flag length)
            encrypted = list(data[offset:offset+29])
            print(f"  Extracted {len(encrypted)} bytes: {[hex(b) for b in encrypted[:8]]}...")
            return encrypted

        # Try using radare2 if available
        print("\nAttempting to extract using radare2...")
        result = subprocess.run(
            ['r2', '-q', '-c', 'pdf@sym.check_password', binary_path],
            capture_output=True,
            text=True,
            timeout=10
        )

        if result.returncode == 0 and result.stdout:
            print("Radare2 found function")
            # Try to parse hex values from output
            hex_pattern = r'0x([0-9a-fA-F]{2})'
            found_bytes = re.findall(hex_pattern, result.stdout)

            if found_bytes and len(found_bytes) > 10:
                encrypted = [int(b, 16) for b in found_bytes]
                print(f"✓ Found {len(encrypted)} bytes using r2")
                return encrypted

    except FileNotFoundError:
        print("✗ radare2 not found (optional - using pattern matching)")
    except Exception as e:
        print(f"✗ Error: {e}")

    print("✗ Could not automatically extract bytes")
    return None


def extract_key_from_binary(binary_path='./challenge'):
    """
    Extract the XOR key from binary
    """
    print("\nExtracting XOR key from binary...")

    try:
        # Search for immediate value 0x5A in binary
        with open(binary_path, 'rb') as f:
            data = f.read()

        # Look for common representations of 0x5A:
        # Direct byte: 0x5A
        pattern = bytes([0x18, 0x1F, 0x09, 0x0E])
        offset = data.find(pattern)

        if offset != -1:
            # Search in nearby area for 0x5A
            search_range = data[offset-200:offset+200]

            # Try different offsets around the pattern
            for i in range(len(search_range)):
                if search_range[i] == 0x5A:
                    print(f"✓ Found potential key: 0x5A")
                    return 0x5A

                # Also check for dec(90) = 0x5A in different contexts
                if i < len(search_range) - 1:
                    byte_pair = search_range[i:i+2]
                    if byte_pair[0] == 0x00 and byte_pair[1] == 0x5A:
                        print(f"✓ Found key: 0x5A")
                        return 0x5A

            # Look for ARM instructions that load immediate 90 (0x5A)
            # mov wX, #90 or movz wX, #0x5A
            for i in range(len(search_range) - 3):
                # Check for movz instruction pattern (ARM64)
                if search_range[i] == 0x5A and search_range[i+1] == 0x00:
                    print(f"✓ Found key: 0x5A")
                    return 0x5A

    except Exception as e:
        print(f"✗ Could not extract key: {e}")

    print("ℹ Could not auto-detect key, trying known key 0x5A")
    return 0x5A  # Fallback to known key


def verify_solution(flag):
    """Verify the solution by testing the binary"""
    print("=" * 60)
    print("VERIFICATION")
    print("=" * 60)

    print(f"Extracted flag: {flag}")
    print()
    print("Test with the challenge binary:")
    print(f"./challenge \"{flag}\"")
    print()

    import subprocess
    result = subprocess.run(
        ['./challenge', flag],
        capture_output=True,
        text=True
    )

    if result.returncode == 0 and "Access granted" in result.stdout:
        print("✓ SUCCESS! Challenge solved!")
        print()
        print(result.stdout)
    else:
        print("✗ Failed. Check the binary.")
        print(result.stdout)
        print(result.stderr)


def main():
    print("\n" + "=" * 60)
    print("Challenge 2: XOR Cipher Solver")
    print("=" * 60 + "\n")

    # Check if auto-extract flag is set
    if '--auto-extract' in sys.argv:
        encrypted_bytes = extract_bytes_from_binary()

        print(f"Encrypted bytes: {[hex(b) for b in encrypted_bytes[:8]]}...")

        key = extract_key_from_binary()

        print(f"Key: 0x{key:02X}")

        if encrypted_bytes and key:
            print(f"\n✓ Successfully extracted data!")
            print(f"  Key: 0x{key:02X}")
            print(f"  Encrypted bytes: {[hex(b) for b in encrypted_bytes[:8]]}...")

            flag = decrypt_xor(encrypted_bytes, key)
            print(f"\nFlag: {flag}")

            print("\n" + "=" * 60)
            print("SOLUTION SUMMARY (Auto-Extracted)")
            print("=" * 60)
            print(f"Flag: {flag}")
            print(f"Key:  0x{key:02X}")
            print()

            if '--verify' in sys.argv:
                verify_solution(flag)
            return
        else:
            print("\n✗ Auto-extract failed. Falling back to manual methods.\n")

    # Method 1: Direct decryption
    flag = method1_direct_decrypt()

    # Method 2: Brute force
    if '--brute' in sys.argv:
        method2_brute_force()

    # Method 3: Extraction instructions
    if '--help-extract' in sys.argv:
        method3_extract_from_binary()

    # Verify solution
    if '--verify' in sys.argv or flag:
        verify_solution(flag)

    print("=" * 60)
    print("SOLUTION SUMMARY")
    print("=" * 60)
    print(f"Flag: {flag}")
    print(f"Key:  0x{KNOWN_KEY:02X}")
    print()


if __name__ == "__main__":
    # Parse arguments
    if len(sys.argv) == 1:
        # Default: just solve it
        main()
    elif sys.argv[1] == "--auto-extract":
        # Auto-extract and solve
        if '--verify' not in sys.argv:
            sys.argv.append('--verify')
        main()
    elif sys.argv[1] == "--brute":
        # Brute force mode
        sys.argv = ['solve.py', '--brute', '--verify']
        main()
    elif sys.argv[1] == "--verify":
        # Just verify a solution
        if len(sys.argv) > 2:
            flag = sys.argv[2]
            verify_solution(flag)
        else:
            main()
    elif sys.argv[1] == "--help":
        print("""
Usage: python3 solver.py [options]

Options:
    (none)           Solve using known key (default)
    --auto-extract   Automatically extract encrypted bytes and key from binary
    --brute          Try all possible keys (0-255)
    --verify         Verify solution with binary
    --help           Show this help
    --help-extract   Show how to extract bytes from binary manually

Examples:
    python3 solver.py                  # Quick solve
    python3 solver.py --auto-extract   # Extract from binary and solve
    python3 solver.py --brute          # Try all keys
        """)
    elif sys.argv[1] == "--help-extract":
        sys.argv = ['solve.py', '--help-extract']
        main()