#include <stdio.h>
#include <stdlib.h>

int main(void) {
    size_t n = 3;
    (void)n; /* Used in your allocation expression. */
    int *counts = NULL; /* Replace NULL with the allocation. */
    if (counts == NULL) {
        return 1;
    }
    /* Safe initial values while you work; replace with 2, 5, 7. */
    counts[0] = 0;
    counts[1] = 0;
    counts[2] = 0;
    printf("Repairs: %d\n", counts[0] + counts[1] + counts[2]);
    free(counts);
    return 0;
}
