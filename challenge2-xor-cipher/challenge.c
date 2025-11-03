#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void print_banner() {
    printf("\n========================================\n");
    printf("   SECURE PASSWORD SYSTEM v2.0\n");
    printf("========================================\n\n");
}

void check_password(const char* input) {
    // The encrypted flag
    unsigned char encrypted_flag[] = {
        0x38, 0x3F, 0x29, 0x2E, 0x19, 0x0E, 0x1C, 0x21,
        0x16, 0x3F, 0x3B, 0x28, 0x34, 0x33, 0x34, 0x3D,
        0x05, 0x02, 0x15, 0x08, 0x05, 0x19, 0x33, 0x2A,
        0x32, 0x3F, 0x28, 0x29, 0x27
    };

    // XOR key
    unsigned char xor_key = 0x5A;  // 'Z' in ASCII

    int input_len = strlen(input);

    if (input_len != sizeof(encrypted_flag)) {
        printf("[-] Incorrect length. Try again!\n");
        return;
    }

    // Decrypt the flag using XOR
    char decrypted[sizeof(encrypted_flag)];
    for (int i = 0; i < input_len; i++) {
        decrypted[i] = encrypted_flag[i] ^ xor_key;
    }
    decrypted[input_len] = '\0';

    // Check if input matches decrypted flag
    if (strcmp(input, decrypted) == 0) {
        printf("[*] Access granted! Flag: %s\n", decrypted);
        printf("[*] The encryption key was: 0x%02X\n", xor_key);
    } else {
        printf("[-] Incorrect password. Hint: It's encrypted with XOR!\n");
    }
}

int main(int argc, char *argv[]) {
    print_banner();

    if (argc != 2) {
        printf("Usage: %s <password>\n", argv[0]);
        printf("Hint: The password is XOR encrypted with a single byte key\n");
        return 1;
    }

    check_password(argv[1]);

    return 0;
}
