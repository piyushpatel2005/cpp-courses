#include <stdio.h>
int main(void) {
    unsigned int flags = 0x3u;
    unsigned int warning = 0x1u;
    (void)warning; /* This placeholder does not change warning. */
    /* TODO (Task 1): Insert the XOR update that toggles warning here. */
    printf("Flags: %u\n", flags);
    return 0;
}
