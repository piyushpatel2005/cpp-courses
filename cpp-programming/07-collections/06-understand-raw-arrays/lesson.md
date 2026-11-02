---
title: "Recognize a Raw Array"
slug: understand-raw-arrays
order: 6
language: cpp
runtime: pyodide
lesson_type: coding
summary: "Read built-in array syntax while preferring standard containers."
seo_title: "Recognize a Raw Array | C++ Programming"
seo_description: "Read built-in array syntax while preferring standard containers."
seo_keywords: ["C++", "understand raw arrays", "Arrays and Vectors"]
---

You may meet older C++ code that writes an array without `std::array`. This is a **built-in array**, often called a raw array. Understanding its spelling helps you read existing programs; for new fixed-size collections, prefer `std::array` because its interface keeps the size easy to use.

```cpp
#include <iostream>
int main() {
    int readings[3]{11, 14, 12};
    int total = 0;
    for (int reading : readings) {
        total += reading;
    }
    std::cout << readings[1] << '\n';
    std::cout << total << '\n';
}
```

Here `int readings[3]` declares three integers. The length appears after the variable name, unlike `std::array<int, 3>`. The braces initialize all three values, and indexing still begins at zero. This example prints `14` and `37`.

A raw array has no `.size()` member. A range-based loop works with a local raw array because the compiler can see its length there. For an indexed loop, keep an explicit correct count. Do not try to discover the length by reading until a special-looking value: ordinary integers do not mark an array's end.

The fixed bound in these declarations is known at compile time. Do not use a changing runtime variable as the array bound; use a vector for a length that needs to change. Also, do not leave local numeric elements uninitialized and then read them. Empty braces, as in `int counts[3]{};`, initialize the integers to zero.

You can replace an individual raw-array element, but you cannot assign an entire raw array to another with `=`. Passing a raw array to a function also differs from passing a standard container; you do not need that behavior for this exercise. Keep `counts` local and use the indexing and range-loop patterns you already know. Only the declaration syntax has changed here.

## Your Tasks

1. Initialize `first` from the first element of the raw array `counts`. Expect `First: 6`.
2. Add each `count` to `total` inside the supplied range loop. Expect `Raw total: 15`.

Edit **main.cpp**, then select **Run** to inspect the Console. Select **Submit** to check your completed tasks.
