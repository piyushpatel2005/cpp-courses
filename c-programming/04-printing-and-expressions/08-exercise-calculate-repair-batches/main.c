#include <stdio.h>

int main(void) {
    int trays = 3;
    int per_tray = 2;
    int extra = 2;
    /* TODO (Task 1): Replace the temporary total expression. */
    int total = trays + per_tray + extra;
    /* TODO (Task 1): Replace this value with integer division by trays. */
    int whole = total;
    /* TODO (Task 1): Replace this value with conversion before division. */
    double average = total;
    printf("Reflectors: %d | Whole: %d | Average: %.2f\n", total, whole, average);
    return 0;
}
