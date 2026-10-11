---
title: 'Demo: Run Once with do while'
slug: do-while-demo
order: 5
language: c
lesson_type: interactive
runtime: server
summary: Contrast post-tested do while with a pre-tested while loop.
seo_title: 'Demo: Run Once with do while | Learn C Programming'
seo_description: Contrast post-tested do while with a pre-tested while loop.
seo_keywords:
- C programming
- 'demo: run once with do while'
- learn C
---
# Run once, then check

A gate should report an attempt before deciding whether another attempt is allowed. An ordinary `while` checks first and might skip the body. A `do ... while` checks after the body, so the body runs at least once.

```c run
#include <stdio.h>

int main(void) {
    int attempt = 3;
    do {
        printf("Attempt %d\n", attempt);
        attempt++;
    } while (attempt < 3);
    printf("Gate closed\n");
    return 0;
}
```

Trace this carefully. `attempt` begins at 3. The body prints `Attempt 3`, then `attempt++` changes it to 4. Only now does the program check `attempt < 3`. Four fails that test, so the loop ends and `Gate closed` prints.

The trailing `while (attempt < 3);` needs its semicolon. This is different from the `while` header that comes before a body.

Run the example and check for exactly those two lines. If the initial value were 1, the body would print attempts 1 and 2 before the value reached 3 and failed the test. Checking after the body changes when the test happens, not whether an update is needed.

You have now seen test-before-work and work-before-test loops. The next lesson puts one loop inside another to label a shelf grid.
