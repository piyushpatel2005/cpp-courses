#include <stdio.h>

int main(void) {
    int trays = 3;
    int per_tray = 2;
    int extra = 2;
    /* Replace these temporary expressions, one at a time. */
    int total = trays + per_tray + extra;
    int whole = total;
    double average = total;
    printf("Reflectors: %d | Whole: %d | Average: %.2f\n", total, whole, average);
    return 0;
}
