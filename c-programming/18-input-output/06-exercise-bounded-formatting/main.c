#include <stdio.h>

int main(void) {
    char label[32];
    /* TODO (Task 1): Replace -1 with snprintf; preserve the following guard. */
    int written = -1;
    if (written < 0 || (size_t)written >= sizeof label) {
        return 1;
    }
    puts(label);
    return 0;
}
