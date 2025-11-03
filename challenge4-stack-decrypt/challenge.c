#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

void print_banner() {
    printf("\n========================================\n");
    printf("   PREMIUM SECURITY v4.0\n");
    printf("========================================\n\n");
}

void decrypt_string(char* str, int len, int key) {
    // Simple XOR-based decryption
    for (int i = 0; i < len; i++) {
        str[i] ^= key;
        str[i] = (str[i] ^ 0xAA) & 0xFF;
    }
}

void check_password(const char* input) {
    // Encrypted string on the stack
    char encrypted[] = {
        0x8A, 0x8D, 0x9B, 0x9C, 0xAB, 0xBC, 0xAE, 0x93,
        0xAC, 0x91, 0x86, 0x89, 0x85, 0x81, 0x8B, 0xB7,
        0xBB, 0x9C, 0x89, 0x8B, 0x83, 0xB7, 0xA9, 0x86,
        0x89, 0x84, 0x91, 0x9B, 0x81, 0x9B, 0x95
    };

    int len = sizeof(encrypted);
    int decryption_key = 0x42;

    // Decrypt the string
    char decrypted[len + 1];
    for (int i = 0; i < len; i++) {
        decrypted[i] = encrypted[i];
    }
    decrypted[len] = '\0';

    decrypt_string(decrypted, len, decryption_key);

    // Check if input matches decrypted string
    if (strcmp(input, decrypted) == 0) {
        printf("[*] Access granted! Flag: %s\n", decrypted);
    } else {
        printf("[-] Incorrect password.\n");
    }
}

int main(int argc, char *argv[]) {
    print_banner();

    if (argc != 2) {
        printf("Usage: %s <password>\n", argv[0]);
        printf("Hint: The password is decrypted at runtime\n");
        return 1;
    }

    check_password(argv[1]);

    return 0;
}
