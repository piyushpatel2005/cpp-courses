#include <stdio.h>

int main(void) {
    const int slot_limit = 12;
    int filled = 7;
    {
        /* TODO (Task 1): Replace the temporary addition with the free-slot calculation. */
        int free_slots = slot_limit + filled;
        printf("Free slots: %d\n", free_slots);
    }
    /* TODO (Task 1): Insert the fixed-limit print after the inner block. */
    return 0;
}
