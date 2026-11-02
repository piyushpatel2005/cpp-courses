#include <stdio.h>
struct Badge {
    const char *name;
    int number;
};
void print_badge(struct Badge badge) {
    /* TODO (Task 1): Replace this unused-value placeholder with the member print. */
    (void)badge;
}
int main(void) {
    struct Badge badge = {"Ari", 12};
    print_badge(badge);
    return 0;
}
