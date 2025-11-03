#include <stdio.h>
#include <string.h>

char deobfuscate_char(char c) {
    return ((c ^ 0x2B) ^ 0xAA);
}

int main() {
    char encrypted[] = {
        0xCC, 0xE0, 0xF2, 0xF5, 0xE4, 0xF3, 0xE8, 0xEF,
        0xE6, 0xDE, 0xC2, 0xEE, 0xEF, 0xF5, 0xF3, 0xEE,
        0xED, 0xDE, 0xC7, 0xED, 0xEE, 0xF6
    };

    printf("Decrypted: ");
    for (int i = 0; i < sizeof(encrypted); i++) {
        printf("%c", deobfuscate_char(encrypted[i]));
    }
    printf("\n");

    return 0;
}
