#include <stdio.h>
struct Badge { const char *name; int number; };
void print_badge(struct Badge badge) {
    (void)badge; /* Placeholder: replace with a print of the members. */
}
int main(void) {
    struct Badge badge = {"Ari", 12};
    print_badge(badge);
    return 0;
}
