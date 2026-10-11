#include <stdio.h>
#include <stdlib.h>

struct Part { int count; };

int main(void) {
    size_t n = 3;
    (void)n; /* Used in your allocation expression. */
    struct Part *parts = NULL; /* Replace NULL with malloc. */
    if (parts == NULL) {
        return 1;
    }
    /* Replace these safe initial values with the requested counts. */
    parts[0].count = 0;
    parts[1].count = 0;
    parts[2].count = 0;
    printf("Parts: %d\n", parts[0].count + parts[1].count + parts[2].count);
    free(parts);
    return 0;
}
