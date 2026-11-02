---
title: "Sort a Range"
slug: "sort-a-range"
order: 2
language: "cpp"
runtime: "pyodide"
lesson_type: "coding"
summary: "Sort an entire vector using its begin and end iterators."
seo_title: "Sort a Range | C++ Programming"
seo_description: "Sort an entire vector using its begin and end iterators."
seo_keywords: ["C++14", "Algorithms and Containers", "Sort a Range"]
---

A standard algorithm performs a common operation over a range. `std::sort`, declared in `<algorithm>`, rearranges values into order. Here we supply a comparison function that puts smaller values before larger ones. Equal values are retained; sorting does not remove duplicates.

Supply two iterators that describe the range to sort. `std::sort(values.begin(), values.end(), smallerFirst)` includes every element because the end iterator is excluded. Passing the last element's iterator instead would leave that element outside the range. The algorithm needs a container with suitable random-access iterators, such as a vector; this does not mean every container supports `sort` in the same way.

The third argument is the name of a comparison function. It takes two values and returns `true` when the first belongs before the second. Pass `smallerFirst` without parentheses: `sort` calls it as needed, with different pairs of values. Use `<`, not `<=`, so equal values are not each considered earlier than the other. This explicit-comparison form is the one we use in this browser course.

Sorting changes the existing elements' order in place. It does not return a sorted vector. Call it as a statement, then inspect the vector. If you need to preserve the old ordering, copy the vector first and sort the copy.

```cpp
#include <algorithm>
#include <iostream>
#include <vector>

bool shorterFirst(int left, int right) {
    return left < right;
}

int main() {
    std::vector<int> heights{14, 8, 11};
    std::sort(heights.begin(), heights.end(), shorterFirst);
    for (int height : heights) { std::cout << height << '\n'; }
}
```

The example prints `8`, `11`, and `14` on separate lines. Sorting happens in the algorithm call, before the output loop begins. Put your call in the corresponding position in the starter and pass the supplied `smallerFirst` function by name. You do not need another loop or a new vector. The two equal prices should both remain: sorting changes where values appear, not how many values there are.

## Your Tasks

1. Use `std::sort` over the complete `prices` range, passing the supplied `smallerFirst` function as its third argument. The supplied output loop should print `Prices: 120 120 300 450`.

Edit **main.cpp**, then press **Run** to inspect the Console. Press **Submit** to check your work. Keep the supplied probes in place.
