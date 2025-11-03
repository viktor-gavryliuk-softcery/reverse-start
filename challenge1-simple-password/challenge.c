#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void print_banner() {
    printf("\n========================================\n");
    printf("     FLAG CHECKER v1.0\n");
    printf("========================================\n\n");
}

void build_flag(char* output) {
    // Flag characters with offset of 3 (original + 3)
    char flag_chars[] = {
        101, 104, 118, 119, 70, 87, 73, 126,
        90, 104, 111, 102, 114, 112, 104, 98,
        87, 114, 98, 85, 104, 121, 104, 117,
        118, 104, 98, 72, 113, 106, 108, 113,
        104, 104, 117, 108, 113, 106, 128
    };

    int offset = 3;
    int len = sizeof(flag_chars);

    // Reconstruct the flag by subtracting offset
    for (int i = 0; i < len; i++) {
        output[i] = flag_chars[i] - offset;
    }
    output[len] = '\0';
}

void check_password(const char* input) {
    char correct_password[50];
    build_flag(correct_password);

    if (strcmp(input, correct_password) == 0) {
        printf("[*] Correct! You found the flag!\n");
        printf("[*] Flag: %s\n", correct_password);
    } else {
        printf("[-] Incorrect password. Try again!\n");
    }
}

int main(int argc, char *argv[]) {
    print_banner();

    if (argc != 2) {
        printf("Usage: %s <password>\n", argv[0]);
        printf("Example: %s mypassword\n", argv[0]);
        return 1;
    }

    check_password(argv[1]);

    return 0;
}
