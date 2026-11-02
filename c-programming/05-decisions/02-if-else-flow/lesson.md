---
title: "How if and else Choose a Path"
slug: if-else-flow
order: 2
language: c
lesson_type: interactive
runtime: server
summary: "Trace an if/else branch and explain why the paths rejoin after the conditional."
seo_title: "How if and else Choose a Path | Learn C Programming"
seo_description: "Trace an if/else branch and explain why the paths rejoin after the conditional."
seo_keywords: ["C programming", "C if else flow", "learn C for beginners"]
---
# One reminder, two paths

The garden club needs one clothing reminder for the current temperature. An `if` uses a condition to choose whether a block runs. An `else` provides the alternative when that condition is false.

![A temperature check selects one clothing message, then both paths reach Check complete.](if-else-control-flow.svg)

```c run
#include <stdio.h>

int main(void) {
    int temperature = 8;
    if (temperature < 10) {
        printf("Bring a coat\n");
    } else {
        printf("Light layers are fine\n");
    }
    printf("Check complete\n");
    return 0;
}
```

Trace the value 8. `8 < 10` is true, so the first block prints `Bring a coat`. C skips the `else` block, then prints `Check complete` because that call is outside both branches.

The parentheses hold the condition. The braces hold the statements for each branch. Use braces even for one statement so that another statement added later stays in the intended block.

## More than two choices

Now you can choose between two paths. What if the club needs three messages: cold, mild, and warm? One `else` puts every remaining temperature in the same group. Add another condition with `else if` to divide that remaining group again. C checks the chain from top to bottom and stops at the first true condition; the final `else` catches what is left.

```c run
#include <stdio.h>

int main(void) {
    int temperature = 16;
    if (temperature < 10) {
        printf("Cold\n");
    } else if (temperature < 20) {
        printf("Mild\n");
    } else {
        printf("Warm\n");
    }
    return 0;
}
```

An `else if` is checked only if the preceding condition was false. Here 16 fails `< 10` but passes `< 20`, so the program prints `Mild` and skips the final `else`.

| Temperature | First test: `< 10` | Next test: `< 20` | Message |
| --- | --- | --- | --- |
| 9 | True | Not reached | Cold |
| 10 | False | True | Mild |
| 19 | False | True | Mild |
| 20 | False | False | Warm |

Only the first matching branch runs. Run both examples and compare their fixed values with the table. In an editable exercise, test just below, exactly at, and just above a threshold: that is where `<` and `<=` make a difference.
