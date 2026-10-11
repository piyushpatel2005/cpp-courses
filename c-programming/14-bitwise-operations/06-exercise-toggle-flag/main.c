#include <stdio.h>
int main(void) {
    unsigned int flags = 0x3u;
    unsigned int warning = 0x1u;
    (void)warning; /* This placeholder does not change warning. */
    /* Toggle warning here. */
    printf("Flags: %u\n", flags);
    return 0;
}
