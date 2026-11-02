---
title: "Understand Iterators"
slug: "understand-iterators"
order: 1
language: "cpp"
runtime: "pyodide"
lesson_type: "coding"
summary: "Walk a half-open vector range without dereferencing its end iterator."
seo_title: "Understand Iterators | C++ Programming"
seo_description: "Walk a half-open vector range without dereferencing its end iterator."
seo_keywords: ["C++14", "Algorithms and Containers", "Understand Iterators"]
---

You have used range loops to read vectors while the vectors manage their own storage. Library algorithms need a way to identify which part of that storage to visit. An iterator represents a position. For a nonempty vector, `begin()` identifies its first element and `end()` marks the position just past the last one. Neither iterator owns the vector or keeps it alive.

The pair is a **half-open range**, often written `[begin, end)`: include the first position, stop before the second. This convention makes an empty range natural—its beginning and end are equal. It also lets the same loop process one value, many values, or no values without inventing a special last index.

`auto position = values.begin();` asks the compiler to infer the iterator's type from the expression. It does not remove static typing; the inferred type is fixed for that variable. `*position` accesses the current element, `++position` advances to the next position, and `position != values.end()` checks whether there is still an element to visit. Check before dereferencing.

```cpp
#include <iostream>
#include <vector>
int main() {
    std::vector<int> readings{7, 9};
    for (auto position = readings.begin(); position != readings.end(); ++position) {
        std::cout << *position << '\n';
    }
}
```

The example prints `7` then `9`. It never reads the past-the-end position. Changes to a vector's storage can invalidate iterators, so this loop only reads values and does not add or erase elements while walking. The task supplies the traversal structure; your change uses the current value to build a running total. A second call with an empty vector confirms that equal endpoints naturally skip the loop.


![A Range Stops Before end().](understand-iterators-example.svg)

The range includes the first element and excludes `end()`. The orange box is an end marker, not a fourth value.

## Your Tasks

1. Inside `sum`'s iterator loop, add the value at `position` to `total`. The supplied probes should print `Total: 13` and `Empty: 0`.

Edit **main.cpp**, then press **Run** to inspect the Console. Press **Submit** to check your work. Keep the supplied probes in place.
