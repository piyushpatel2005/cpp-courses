---
title: "Revise a List Safely"
slug: change-and-remove-values
order: 4
language: cpp
runtime: pyodide
lesson_type: coding
summary: "Replace vector elements and remove the last value safely."
seo_title: "Revise a List Safely | C++ Programming"
seo_description: "Replace vector elements and remove the last value safely."
seo_keywords: ["C++", "change and remove values", "Arrays and Vectors"]
---

An updated stock count belongs in the existing position; a canceled entry should disappear. These are different operations. Assigning to `counts[0]` replaces the first element without changing the length. Calling `pop_back()` removes the last element and reduces the length by one.

```cpp
#include <vector>
#include <iostream>
int main() {
    std::vector<int> counts{5, 8, 3};
    counts[0] = 6;
    if (!counts.empty()) {
        counts.pop_back();
    }
    std::cout << counts[0] << '\n';
    std::cout << counts.size() << '\n';
}
```

The example prints `6` and `2`. The replacement leaves the other values alone; the removal discards the final `3`. `pop_back()` takes no argument and does not return the removed value. If you needed that value, you would read it before removing it, after checking that an element exists.

`empty()` answers a yes-or-no question: is the size zero? The `!` operator reverses that answer. Thus `!counts.empty()` means “there is at least one element.” Never call `pop_back()` on an empty vector. Likewise, only read or assign `counts[0]` when at least one element exists.

After removal, the old final index is no longer valid. Check boundaries using the current size, not the size before the change. You can use a safe forward indexed loop to replace several values, but do not change the vector's length while a range-based loop is walking through it.

There are two separate lists in the starter. Correcting the first count in `corrected` should leave its size alone. Removing the last count in `canceled` should leave its earlier values alone. Put each operation inside its supplied nonempty check. The output for `corrected[0]` is safe here because that fixture starts nonempty and your edit does not remove anything from it.

## Your Tasks

1. Replace the first element of `corrected` with `11` inside its guard. Expect `Corrected: 11`.
2. Remove the final element of `canceled` inside its guard. Expect `Remaining: 2`.

Edit **main.cpp**, then select **Run** to inspect the Console. Select **Submit** to check your completed tasks.
