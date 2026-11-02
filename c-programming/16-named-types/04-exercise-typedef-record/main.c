#include <stdio.h>
typedef struct {
    const char *label;
    int meters;
} RibbonRecord;
int main(void) {
    /* TODO (Task 1): Replace the temporary label and length in this initializer. */
    RibbonRecord ribbon = {"Pending", 0};
    printf("%s: %d meters\n", ribbon.label, ribbon.meters);
    return 0;
}
