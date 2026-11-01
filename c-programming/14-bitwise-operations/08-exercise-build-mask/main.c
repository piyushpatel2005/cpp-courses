#include <stdio.h>
int main(void) {
    unsigned int flags = 0x2u;
    /* TODO (Task 1): Replace 0 with the unsigned shift that builds the mask. */
    unsigned int mask = 0;
    flags |= mask;
    printf("Flags: %u\n", flags);
    return 0;
}
