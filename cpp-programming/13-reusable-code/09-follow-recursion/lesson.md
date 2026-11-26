---
title: "Follow Recursion"
slug: "follow-recursion"
order: 9
language: "cpp"
runtime: "pyodide"
lesson_type: "coding"
summary: "Trace a function that solves a smaller version of its own problem."
seo_title: "Follow Recursion | C++ Programming"
seo_description: "Trace a function that solves a smaller version of its own problem."
seo_keywords: ["C++14", "Reusable Code", "follow recursion"]
---

A function can call itself. This is **recursion**, and it is useful when a problem naturally shrinks into another instance of the same problem. Every safe recursive design needs a stopping case and progress toward that case.

```cpp
#include <iostream>
int sumDown(int n) {
    if (n <= 0) return 0;
    return n + sumDown(n - 1);
}
int main() {
    std::cout << sumDown(3) << '\n';
}
```

For `sumDown(3)`, the outer call waits for `sumDown(2)`, which waits for `sumDown(1)`. The call with zero returns immediately. The waiting additions then finish in reverse order: the call with `n = 1` returns `1 + 0`, the call with `n = 2` returns `2 + 1`, and the original call returns `3 + 3`. Each active call has its own parameter `n`; changing the argument in the next call does not overwrite the caller's parameter.

The `n <= 0` branch is the **base case**. The subtraction makes progress. Without either part, calls could continue until the program runs out of space for active calls. A loop would be a simpler choice for many counting jobs, and it avoids this growth in call depth.

Your function counts how many boxes are needed for a short chain: a chain of zero needs zero boxes, and every additional link adds one box before handling the shorter chain. The starter already handles nonpositive inputs safely. Complete only the recursive step. The supplied positive input is intentionally small; recursion is not permission to ignore resource limits.

Before running your edit, trace a call with two links. The calls should reach one link and then zero; each waiting call adds its own box when the next result returns. Keep the supplied base case in place so zero links still needs zero boxes.


![Calls Go Down, Results Come Back.](follow-recursion-example.svg)

This separate `sum` example uses the nonnegative argument 2: return 0 when `n == 0`, otherwise return `n + sum(n - 1)`. The base call returns 0; the waiting calls then return 1 and 3.

## Your Tasks

Edit **main.cpp**; the supplied Console probes already call your code.

1. Complete the recursive step as one box plus the result for one fewer link. Expect `Boxes: 4` and `Empty chain: 0`.

Use **Run** to inspect the Console, then **Submit** to check your work.
