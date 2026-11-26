---
title: "Keep a Fixed Set of Counts"
slug: fixed-size-arrays
order: 1
language: cpp
runtime: pyodide
lesson_type: coding
summary: "Store and safely read a fixed-size std::array."
seo_title: "Keep a Fixed Set of Counts | C++ Programming"
seo_description: "Store and safely read a fixed-size std::array."
seo_keywords: ["C++", "fixed size arrays", "Arrays and Vectors"]
---

A stock shelf has three compartments. Instead of making a separate variable for every compartment, keep their counts together. A **collection** holds several values under one name. Each stored value is an **element**.

`std::array<int, 3>` means an array containing exactly three integers. The angle brackets configure the type: `int` is the element type and `3` is the fixed element count. Include `<array>` to use it. The values inside braces initialize the elements from left to right.

```cpp
#include <array>
#include <iostream>
int main() {
    std::array<int, 3> trays{6, 2, 9};
    std::cout << trays[0] << '\n';
    std::cout << trays.size() << '\n';
}
```

This prints `6`, then `3`. Square brackets select an element by its **index**, or position number. Indexing starts at zero, so these three positions are `0`, `1`, and `2`. The count is three, but index three is not a valid position. `size()` reports the count; it does not read an element.

The indexing idea is the same one you used for string characters. What changes is the element type: here each position holds an `int`. This array always has three positions, though the values in them can change. Choose a fixed-size array when the count is part of the design, such as one total for each day of a week.

`operator[]` (the square-bracket operation) does not provide a safe fallback for an invalid index. Only use an index you know is smaller than `size()`. In this lesson the three supplied elements make index `1` safe. Leave the output statements in place: they show the values of your expressions, so you can concentrate on reading the collection.

The starter uses `std::size_t` for `compartments`. This standard unsigned integer type represents sizes and nonnegative indices; the `<array>` header makes it available here. It is not a negative-number type. Keeping a size in its size type avoids squeezing a potentially large count into an `int`.


The diagram uses a separate four-element array to show why a count and a final index differ.

![Four Elements, Zero-Based Indexes.](fixed-size-arrays-example.svg)

This array has four elements but no element at index 4. The notation `[0, 4)` includes 0 and stops before 4.

## Your Tasks

1. Initialize `middle` from the second element of `stock`. The supplied line should print `Middle: 5`.
2. Initialize `compartments` with `stock.size()`. Expect `Compartments: 3`.

Edit **main.cpp**, then select **Run** to inspect the Console. Select **Submit** to check your completed tasks.
