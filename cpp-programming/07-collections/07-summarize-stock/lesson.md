---
title: "Summarize Shelf Stock"
slug: summarize-stock
order: 7
language: cpp
runtime: pyodide
lesson_type: coding
summary: "Combine collection traversal with totals and low-stock counts."
seo_title: "Summarize Shelf Stock | C++ Programming"
seo_description: "Combine collection traversal with totals and low-stock counts."
seo_keywords: ["C++", "summarize stock", "Arrays and Vectors"]
---

A shelf summary should answer two different questions: how many units are stored, and how many bins need attention? A vector gives both calculations the same input without requiring one variable per bin.

The supplied stock counts are `7, 2, 0, 5`. A low-stock bin means a count strictly below three, so both two and zero qualify. The total includes every value, even a low one. Keeping these definitions separate prevents a common mistake: totaling only the bins selected by the condition.

You already know the two building blocks. A running total starts at zero and adds every visited value. A conditional counter also starts at zero, but increments only when a condition holds. For example, a separate attendance list might count busy sessions like this:

```cpp
#include <vector>
#include <iostream>
int main() {
    std::vector<int> guests{12, 4, 18};
    int busy = 0;
    for (int count : guests) {
        if (count >= 10) {
            ++busy;
        }
    }
    std::cout << busy << '\n';
}
```

That program prints `2`. A threshold comparison describes a category; it does not change any list elements.

Finish the first loop and check the unit total before writing the low-stock condition in the second. The updates mean different things: the total increases by the number of units, but the low-stock counter increases by one for each qualifying bin. A bin with zero units still counts as one low-stock bin. Neither loop needs an index because both work directly with each value.

## Your Tasks

1. Accumulate every `units` value in `total`. Expect `Stock units: 14`.
2. Increment `low` for each bin with fewer than three units. Expect `Low bins: 2`.

Edit **main.cpp**, then select **Run** to inspect the Console. Select **Submit** to check your completed tasks.

Your report now turns a collection of values into a useful summary. Continue to the section quiz when both checks pass.
