---
title: 'Demo: Select a Fixed Choice with switch'
slug: switch-demo
order: 4
language: c
lesson_type: interactive
runtime: server
summary: Use switch, case, break, and default for discrete integer choices.
seo_title: 'Demo: Select a Fixed Choice with switch | Learn C Programming'
seo_description: Use switch, case, break, and default for discrete integer choices.
seo_keywords:
- C programming
- 'demo: select a fixed choice with switch'
- learn C
---
# Match a route number

A route number selects one destination: 1 means Harbor and 2 means Hill. A `switch` fits these fixed integer choices. Use `if` instead when the question is a range, such as age being at least 12.

```c run
#include <stdio.h>

int main(void) {
    int route = 2;
    switch (route) {
        case 1:
            printf("Harbor\n");
            break;
        case 2:
            printf("Hill\n");
            break;
        default:
            printf("Unknown route\n");
            break;
    }
    return 0;
}
```

`switch (route)` reads the value of `route`, then starts at the matching `case` label. A label ends with a colon, not a semicolon. Here route 2 reaches the second case, prints `Hill`, then `break` exits the switch.

Without that `break`, execution would continue into the following code, including another case's statements. This is **fall-through**; C does not automatically stop when it reaches a new label.

`default` is the fallback when no case matches. If the route were 9, it would print `Unknown route`. After the switch ends, execution continues at `return 0;`.

Run the route-2 example and trace which statements it skips. Case labels name fixed integer choices rather than tests of the selected value; a label such as `case route > 2:` is not how you write a range check.
