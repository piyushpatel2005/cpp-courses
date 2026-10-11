#include <stdio.h>
enum Signup { WAITING, CONFIRMED };
int main(void) {
    enum Signup state = WAITING;
    printf("Confirmed: %d\n", state == CONFIRMED);
    return 0;
}
