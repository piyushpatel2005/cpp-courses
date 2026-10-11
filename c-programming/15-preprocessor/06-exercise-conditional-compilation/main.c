#include <stdio.h>
#define SHOW_DEBUG
int main(void) {
    int stock = 6;
#ifdef SHOW_DEBUG
    /* Print the diagnostic here. */
#endif
    printf("Stock: %d\n", stock);
    return 0;
}
