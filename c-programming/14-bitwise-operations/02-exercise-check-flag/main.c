#include <stdio.h>
int main(void) {
    unsigned int flags = 0xDu; /* low bits 1101 */
    unsigned int inspection = 0x4u;
    (void)flags;
    (void)inspection; /* Keep unused placeholders warning-free. */
    /* TODO (Task 1): Replace 0 inside the cast with the masked-bit comparison. */
    printf("Inspected: %u\n", (unsigned int)(0));
    return 0;
}
