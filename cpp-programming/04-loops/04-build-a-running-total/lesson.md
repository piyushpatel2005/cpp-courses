---
title: "Build a Running Total"
slug: "build-a-running-total"
order: 4
language: "cpp"
runtime: "pyodide"
lesson_type: "coding"
summary: "Accumulate a result across several loop iterations."
seo_title: "Build a Running Total | C++ Programming"
seo_description: "Accumulate a result across several loop iterations."
seo_keywords: ["C++", "loops", "build a running total"]
---

Some repeated work produces one final answer rather than a line each time. A **running total**, also called an accumulator, remembers how much has been collected so far.

Start the total before the loop. Add the current contribution inside the loop. Display the finished total after the loop.

```cpp
#include <iostream>

int main() {
    int minutes = 0;
    for (int session = 1; session <= 3; session = session + 1) {
        minutes = minutes + 10;
    }
    std::cout << minutes << '\n';
    return 0;
}
```

The total moves from 0 to 10, then 20, then 30. The assignment reads the old value on the right before storing the new value on the left. `minutes += 10` is a shorter spelling of the same update, but the longer spelling is fine.

Declaring `minutes = 0` inside the loop would start a new total on every iteration. That would forget earlier contributions. Printing inside the body would show intermediate totals; printing after the closing brace shows only the final result.

In your program, volunteers prepare 1 pack on day 1, 2 on day 2, and so on through day 5. Unlike the example's fixed contribution of 10 minutes, the amount added now changes each time: use the day counter itself. Keep `totalPacks` outside the loop and add each contribution to what it already holds. Its supplied output belongs after the loop, once all days have been counted.

## Your Tasks

1. Use a `for` loop to add the day numbers 1 through 5 to `totalPacks`. The supplied output should become `Packs: 15`.

Edit **main.cpp**, press **Run** to inspect the Console, then **Submit** to check your work.
