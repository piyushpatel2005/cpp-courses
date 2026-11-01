#include <stdio.h>
struct Crate {
    int items;
    double kilograms;
};
int main(void) {
    /* TODO (Task 1): Replace both temporary member values in this initializer. */
    struct Crate crate = {.items = 0, .kilograms = 0.0};
    printf("Crate: %d items, %.1f kg\n", crate.items, crate.kilograms);
    return 0;
}
