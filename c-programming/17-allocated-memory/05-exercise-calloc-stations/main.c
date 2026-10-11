#include <stdio.h>
#include <stdlib.h>

int main(void) {
    size_t stations = 3;
    (void)stations; /* Used in your allocation expression. */
    int *visits = NULL; /* Replace NULL with calloc. */
    if (visits == NULL) {
        return 1;
    }
    /* Set the third counter here. */
    printf("Stations: %d, %d, %d\n", visits[0], visits[1], visits[2]);
    free(visits);
    return 0;
}
