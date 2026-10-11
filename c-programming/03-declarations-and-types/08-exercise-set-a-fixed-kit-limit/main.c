#include <stdio.h>

int main(void) {
    const int slot_limit = 12;
    int filled = 7;
    {
        /* Replace this addition with the available-slot calculation. */
        int free_slots = slot_limit + filled;
        printf("Free slots: %d\n", free_slots);
    }
    /* Print the fixed limit here. */
    return 0;
}
