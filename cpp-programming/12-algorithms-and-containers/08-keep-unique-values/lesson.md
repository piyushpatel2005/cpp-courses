---
title: "Keep Unique Values"
slug: "keep-unique-values"
order: 8
language: "cpp"
runtime: "pyodide"
lesson_type: "coding"
summary: "Use a set to keep one occurrence of each value."
seo_title: "Keep Unique Values | C++ Programming"
seo_description: "Use a set to keep one occurrence of each value."
seo_keywords: ["C++14", "Algorithms and Containers", "Keep Unique Values"]
---

A map associates keys with values. A set keeps only keys, with no separate mapped value. Use `std::set<T>` from `<set>` when you want a collection of distinct values. Inserting a value that is already present does not add another copy.

A set's default iteration order is sorted by its values. This is different from a vector, which preserves the sequence you build unless you rearrange it. A set is therefore suitable for a unique sorted list of labels, but not for a queue where arrival order matters or a log where repeated events must be preserved.

`insert(value)` attempts to add a value, `size()` reports how many distinct values are stored, and `count(value)` returns either zero or one. It cannot return two for an ordinary set because duplicates are not stored. You can traverse a set with a range loop just as you traversed a vector; each loop value is an element, not a key-value pair.

```cpp
#include <iostream>
#include <set>
#include <string>
int main() {
    std::set<std::string> colors;
    colors.insert("blue");
    colors.insert("amber");
    colors.insert("blue");
    for (std::string color : colors) { std::cout << color << '\n'; }
}
```

The example prints `amber` and `blue`. The second attempt to insert `blue` adds nothing. Your source vector similarly contains a repeated destination. Inside the supplied loop, try inserting every `place`; you do not need an `if` to check whether it is already present. The set handles duplicates. The final traversal shows the set's sorted order rather than the order in which requests arrived.

## Your Tasks

1. Insert each `place` into `destinations` inside the supplied loop. The result should contain three unique names and print `Destinations: Hall Library Park`.

Edit **main.cpp**, then press **Run** to inspect the Console. Press **Submit** to check your work. Keep the supplied probes in place.
