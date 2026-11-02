#include <stdio.h>
#include <stdlib.h>

struct Part {
    int count;
};

int main(void) {
    size_t n = 3;
    (void)n; /* Used in your allocation expression. */
    /* TODO (Task 1): Replace NULL with malloc; keep the failure check. */
    struct Part *parts = NULL;
    if (parts == NULL) {
        return 1;
    }
    /* TODO (Task 1): Replace this safe zero with the first part count. */
    parts[0].count = 0;
    /* TODO (Task 1): Replace this safe zero with the second part count. */
    parts[1].count = 0;
    /* TODO (Task 1): Replace this safe zero with the third part count. */
    parts[2].count = 0;
    printf("Parts: %d\n", parts[0].count + parts[1].count + parts[2].count);
    free(parts);
    return 0;
}
