#include <stdio.h>

int main(void) {
    char label[32];
    int written = -1; /* Replace -1 with the snprintf call. */
    if (written < 0 || (size_t)written >= sizeof label) {
        return 1;
    }
    puts(label);
    return 0;
}
