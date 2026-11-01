#include <stdio.h>
#include <stdlib.h>

int main(void) {
    size_t stations = 3;
    (void)stations; /* Used in your allocation expression. */
    /* TODO (Task 1): Replace NULL with calloc; keep the failure check. */
    int *visits = NULL;
    if (visits == NULL) {
        return 1;
    }
    /* TODO (Task 1): Insert the third-counter assignment here. */
    printf("Stations: %d, %d, %d\n", visits[0], visits[1], visits[2]);
    free(visits);
    return 0;
}
