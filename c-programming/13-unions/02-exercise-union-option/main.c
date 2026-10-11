#include <stdio.h>
union TicketValue { int bay; char priority; };
int main(void) {
    union TicketValue ticket = {.priority = '?'};
    /* Set the priority member here. */
    printf("Priority: %c\n", ticket.priority);
    return 0;
}
