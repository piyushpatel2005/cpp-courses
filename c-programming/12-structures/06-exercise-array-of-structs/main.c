#include <stdio.h>
struct Stack {
    const char *label;
    int sheets;
};
int main(void) {
    struct Stack stacks[] = {{"Blue", 2}, {"Green", 4}, {"Red", 3}};
    (void)stacks; /* This placeholder does not change the array. */
    int total = 0;
    /* TODO (Task 1): Insert the loop that adds all three sheets members here. */
    printf("Sheets: %d\n", total);
    return 0;
}
