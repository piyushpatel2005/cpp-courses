#include <stdio.h>
typedef struct { const char *label; int meters; } RibbonRecord;
int main(void) {
    RibbonRecord ribbon = {"Pending", 0};
    printf("%s: %d meters\n", ribbon.label, ribbon.meters);
    return 0;
}
