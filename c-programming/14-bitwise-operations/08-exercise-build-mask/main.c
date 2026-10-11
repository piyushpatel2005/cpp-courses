#include <stdio.h>
int main(void) {
    unsigned int flags = 0x2u;
    unsigned int mask = 0; /* Build the mask with a shift. */
    flags |= mask;
    printf("Flags: %u\n", flags);
    return 0;
}
