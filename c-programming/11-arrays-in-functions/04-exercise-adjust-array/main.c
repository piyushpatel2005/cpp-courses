#include <stdio.h>

void add_delivery(int stations[], size_t count, int extra) {
    (void) stations;
    (void) count;
    (void) extra;
    /* TODO (Task 1): Insert the loop that adds extra to each element here. */
}

int main(void) {
    int stations[] = {3, 4, 5};
    add_delivery(stations, 3, 2);
    printf("Stations: %d, %d, %d\n", stations[0], stations[1], stations[2]);
    return 0;
}
