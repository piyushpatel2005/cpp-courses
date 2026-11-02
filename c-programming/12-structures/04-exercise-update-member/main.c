#include <stdio.h>
struct Stock {
    const char *label;
    int rolls;
};
int main(void) {
    struct Stock poster = {"Poster paper", 4};
    /* TODO (Task 1): Insert the rolls-member update before this print. */
    printf("%s: %d rolls\n", poster.label, poster.rolls);
    return 0;
}
