#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void print_banner() {
    printf("\n========================================\n");
    printf("   ADVANCED SECURITY v3.0\n");
    printf("========================================\n\n");
}

// Build the correct password character by character
void build_password(char* buffer) {
    // Build: "Mastering_Control_Flow" using obfuscated arithmetic

    // M = 77 = 'A' + 12
    *buffer++ = 'A' + 12;
    // a = 97 = 'z' - 25
    *buffer++ = 'z' - 25;
    // s = 115 = 'z' - 7
    *buffer++ = 'z' - 7;
    // t = 116 = 'z' - 6
    *buffer++ = 'z' - 6;
    // e = 101 = 'z' - 21
    *buffer++ = 'z' - 21;
    // r = ʿ = 'z' - 8
    *buffer++ = 'z' - 8;
    // i = 105 = 'z' - 17
    *buffer++ = 'z' - 17;
    // n = 110 = 'z' - 12
    *buffer++ = 'z' - 12;
    // g = 103 = 'z' - 19
    *buffer++ = 'z' - 19;
    // _ = 95 = '_'
    *buffer++ = '_';
    // C = 67 = 'A' + 2
    *buffer++ = 'A' + 2;
    // o = 111 = 'z' - 11
    *buffer++ = 'z' - 11;
    // n = 110 = 'z' - 12
    *buffer++ = 'z' - 12;
    // t = 116 = 'z' - 6
    *buffer++ = 'z' - 6;
    // r = 114 = 'z' - 8
    *buffer++ = 'z' - 8;
    // o = 111 = 'z' - 11
    *buffer++ = 'z' - 11;
    // l = 108 = 'z' - 14
    *buffer++ = 'z' - 14;
    // _ = 95 = '_'
    *buffer++ = '_';
    // F = 70 = 'A' + 5
    *buffer++ = 'A' + 5;
    // l = 108 = 'z' - 14
    *buffer++ = 'z' - 14;
    // o = 111 = 'z' - 11
    *buffer++ = 'z' - 11;
    // w = 119 = 'z' - 3
    *buffer++ = 'z' - 3;

    *buffer = '\0';
}

// Verify password with checksum
int verify_password(const char* input) {
    char correct[30];
    build_password(correct);

    int len = strlen(input);
    if (len != strlen(correct)) {
        return 0;
    }

    // Calculate checksum
    int input_sum = 0;
    int correct_sum = 0;

    for (int i = 0; i < len; i++) {
        input_sum += input[i];
        correct_sum += correct[i];

        // Early exit check
        if (input[i] != correct[i]) {
            return 0;
        }
    }

    // Final checksum verification (redundant but makes patching harder)
    if (input_sum != correct_sum) {
        return 0;
    }

    return 1;
}

int main(int argc, char *argv[]) {
    print_banner();

    if (argc != 2) {
        printf("Usage: %s <password>\n", argv[0]);
        printf("Hint: Try to understand the obfuscation logic\n");
        return 1;
    }

    if (verify_password(argv[1])) {
        // Build the flag dynamically to avoid detection
        char flag_prefix[10];
        flag_prefix[0] = 'b';
        flag_prefix[1] = 'e';
        flag_prefix[2] = 's';
        flag_prefix[3] = 't';
        flag_prefix[4] = 'C';
        flag_prefix[5] = 'T';
        flag_prefix[6] = 'F';
        flag_prefix[7] = '{';
        flag_prefix[8] = '\0';

        char flag_part2[30];
        build_password(flag_part2);  // "Mastering_Control_Flow"

        printf("[*] Correct! Here's the flag: %s%s}\n", flag_prefix, flag_part2);
    } else {
        printf("[-] Incorrect password. The comparison is obfuscated!\n");
    }

    return 0;
}
