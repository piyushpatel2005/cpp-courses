---
title: "Build a Basket"
slug: "build-a-basket"
order: 9
language: "cpp"
runtime: "pyodide"
lesson_type: "coding"
summary: "Combine private storage, safe updates, and const queries in a small basket class."
seo_title: "Build a Basket | C++ Programming"
seo_description: "Combine private storage, safe updates, and const queries in a small basket class."
seo_keywords: ["C++14", "Classes and Objects", "Build a Basket"]
---

A basket needs to remember item prices and report a total. This practical combines the class tools you have used: private state, public operations, and read-only queries. Store prices as integer cents so addition stays a whole-number calculation.

The vector is a member of the basket. Each basket therefore owns its own sequence of prices. An empty vector is already a valid initial state, so no custom constructor is needed. A public adding function is the only entry point for new prices; it can reject negative values before they reach the private collection.

A const total function walks through the stored prices without changing them. Reading each integer by value in a range loop is sufficient. A local running total starts at zero each time the function is called; it should not be a member that accidentally accumulates the same items again across calls. An empty basket therefore totals zero, and reading the total twice should give the same result if no prices were added between calls.

Integer cents avoid fractional rounding in this exercise, but an `int` still has a finite range. The supplied prices and their sum fit comfortably. A larger application would also need to keep accumulated totals within its chosen integer type's range; rejecting negative prices alone does not establish that.

```cpp
#include <iostream>
#include <vector>
class RainLog {
private:
    std::vector<int> millimeters{2, 5, 1};
public:
    int total() const {
        int sum = 0;
        for (int value : millimeters) { sum += value; }
        return sum;
    }
};
int main() {
    const RainLog week;
    std::cout << week.total() << '\n';
}
```

The example prints `8`. Your basket begins empty, so complete `add()` before checking `total()`: there must be stored prices to sum. The negative-price guard is already supplied. Insert after that guard, then replace `total()`'s temporary return with a local sum and loop. The count query is complete too; it uses `std::size_t`, the type returned by the vector's `size()`. Keep that query and the output calls unchanged.

## Your Tasks

1. Append the accepted `cents` to `prices` in `add()`, after the supplied guard. The count should become `Items: 2`.
2. Implement `total()` with a local running total and a range loop over `prices`. Return the sum; the probe should print `Total cents: 375`.

Edit **main.cpp**, then press **Run** to inspect the Console. Press **Submit** to check your work. Keep the supplied probes in place.
