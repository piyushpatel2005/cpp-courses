#include <stdio.h>
#ifndef BADGE_LIMIT
/* TODO (Task 1): Replace only the fallback value 4; keep the guard. */
#define BADGE_LIMIT 4
#endif
int main(void) {
    const int occupied = 4;
    printf("Open slots: %d\n", BADGE_LIMIT - occupied);
    return 0;
}
