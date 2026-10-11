#include <stdio.h>

void swap_counts(int *left, int *right) {
    (void) left;
    (void) right;
    /* Exchange the pointed-to integers here. */
}

int main(void) {
    int a = 4;
    int b = 9;
    swap_counts(&a, &b);
    printf("A: %d, B: %d\n", a, b);
    return 0;
}
