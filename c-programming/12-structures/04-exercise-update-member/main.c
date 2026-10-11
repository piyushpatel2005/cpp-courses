#include <stdio.h>
struct Stock { const char *label; int rolls; };
int main(void) {
    struct Stock poster = {"Poster paper", 4};
    /* Add two to the rolls member here. */
    printf("%s: %d rolls\n", poster.label, poster.rolls);
    return 0;
}
