#include <stdio.h>
struct Crate { int items; double kilograms; };
int main(void) {
    struct Crate crate = {.items = 0, .kilograms = 0.0};
    printf("Crate: %d items, %.1f kg\n", crate.items, crate.kilograms);
    return 0;
}
