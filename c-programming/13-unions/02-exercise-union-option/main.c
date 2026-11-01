#include <stdio.h>
union TicketValue {
    int bay;
    char priority;
};
int main(void) {
    union TicketValue ticket = {.priority = '?'};
    /* TODO (Task 1): Insert the priority-member assignment here. */
    printf("Priority: %c\n", ticket.priority);
    return 0;
}
