#include <stdio.h>

int sum_boxes(const int boxes[], size_t count) {
    (void) boxes;
    (void) count;
    /* TODO (Task 1): Replace this return with a local total, loop, and return. */
    return 0;
}

int main(void) {
    int boxes[] = {2, 4, 7};
    size_t count = sizeof boxes / sizeof boxes[0];
    printf("Boxes: %d\n", sum_boxes(boxes, count));
    return 0;
}
