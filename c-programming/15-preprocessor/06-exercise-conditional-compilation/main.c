#include <stdio.h>
#define SHOW_DEBUG
int main(void) {
    int stock = 6;
#ifdef SHOW_DEBUG
    /* TODO (Task 1): Insert the debug print inside this conditional block. */
#endif
    printf("Stock: %d\n", stock);
    return 0;
}
