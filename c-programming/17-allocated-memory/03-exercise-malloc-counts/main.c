#include <stdio.h>
#include <stdlib.h>

int main(void) {
    size_t n = 3;
    (void)n; /* Used in your allocation expression. */
    /* TODO (Task 1): Replace NULL with the allocation; keep the failure check. */
    int *counts = NULL;
    if (counts == NULL) {
        return 1;
    }
    /* TODO (Task 1): Replace this safe zero with the first repair count. */
    counts[0] = 0;
    /* TODO (Task 1): Replace this safe zero with the second repair count. */
    counts[1] = 0;
    /* TODO (Task 1): Replace this safe zero with the third repair count. */
    counts[2] = 0;
    printf("Repairs: %d\n", counts[0] + counts[1] + counts[2]);
    free(counts);
    return 0;
}
