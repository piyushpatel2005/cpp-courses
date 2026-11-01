#include <stdio.h>
int main(void) {
    unsigned int flags = 0x1u;
    unsigned int ready = 0x8u;
    (void)ready; /* This placeholder does not change ready. */
    /* TODO (Task 1): Insert the OR update here without clearing the old bit. */
    printf("Flags: %u\n", flags);
    return 0;
}
