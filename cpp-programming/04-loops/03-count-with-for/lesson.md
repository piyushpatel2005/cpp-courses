---
title: "Count with For"
slug: "count-with-for"
order: 3
language: "cpp"
runtime: "pyodide"
lesson_type: "coding"
summary: "Keep a counted loop’s start, condition, and update together."
seo_title: "Count with For | C++ Programming"
seo_description: "Keep a counted loop’s start, condition, and update together."
seo_keywords: ["C++", "loops", "count with for"]
---

Numbered tickets need the same small action for each number. A `for` loop puts the three parts of a counting plan on one line: starting state, continuing condition, and update.

```cpp
#include <iostream>

int main() {
    for (int shelf = 2; shelf <= 4; shelf = shelf + 1) {
        std::cout << "Shelf " << shelf << '\n';
    }
    return 0;
}
```

Read the header in pieces. `int shelf = 2` runs once, before the first check. `shelf <= 4` is checked before each body execution. `shelf = shelf + 1` runs after each body execution. The two semicolons separate those parts; the final part has no semicolon before `)`.

The order is therefore start → check → body → update → check again. The example prints shelf numbers 2, 3, and 4. The variable declared in the header belongs to the loop; do not try to use `shelf` after its closing brace.

You saw the shorter update `++booked` in the supplied decision probes. It means the same increase by one as `booked = booked + 1` in that position. In your ticket loop, either form works. Keep the update in the header; there is no need to increase the counter again inside the body.

A boundary deserves special attention: `number < 6` stops before 6, whereas `number <= 6` includes 6. Choose the comparison from the intended output rather than adjusting it by trial and error. Your ticket sequence begins at 3 and includes 6, so both endpoints should appear.

## Your Tasks

1. Use a `for` loop to print `Ticket 3`, `Ticket 4`, `Ticket 5`, and `Ticket 6`, on separate lines.

Edit **main.cpp**, press **Run** to inspect the Console, then **Submit** to check your work.
