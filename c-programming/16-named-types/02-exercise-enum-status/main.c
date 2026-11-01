#include <stdio.h>
enum Signup {
    WAITING,
    CONFIRMED
};
int main(void) {
    /* TODO (Task 1): Replace WAITING with the confirmed enumerator. */
    enum Signup state = WAITING;
    printf("Confirmed: %d\n", state == CONFIRMED);
    return 0;
}
