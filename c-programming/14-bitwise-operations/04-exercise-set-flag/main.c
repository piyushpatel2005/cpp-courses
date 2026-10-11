#include <stdio.h>
int main(void) {
    unsigned int flags = 0x1u;
    unsigned int ready = 0x8u;
    (void)ready; /* This placeholder does not change ready. */
    /* Set ready without clearing the old bit. */
    printf("Flags: %u\n", flags);
    return 0;
}
