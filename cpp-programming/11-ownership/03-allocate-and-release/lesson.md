---
title: "Allocate and Release"
slug: "allocate-and-release"
order: 3
language: "cpp"
runtime: "pyodide"
lesson_type: "coding"
summary: "Recognize a matched raw allocation and release without using a dangling pointer."
seo_title: "Allocate and Release | C++ Programming"
seo_description: "Recognize a matched raw allocation and release without using a dangling pointer."
seo_keywords: ["C++14", "Lifetime and Ownership", "Allocate and Release"]
---

Most local values do not need manual memory management. Occasionally you will read older code that uses `new` and `delete`, so it helps to recognize the responsibility they create. `new int(9)` creates an initialized integer with dynamic storage duration and returns a pointer to it. Unlike an ordinary local integer, that allocated integer does not disappear merely because the pointer variable leaves its scope.

Someone must eventually release the allocation. For one object created with plain `new`, use `delete` on its owning pointer exactly once. Deleting destroys the object and releases its storage. It does not automatically change the pointer variable to null. Set the pointer to `nullptr` afterward if the variable remains in use, and never dereference it after deletion.

Losing the only pointer without deleting the object leaks storage. Deleting twice or reading the released object is invalid. We will not run either mistake. Assigning `nullptr` clears only that pointer variable; it cannot repair another pointer that still holds the released address. Arrays have a different matching allocation form; this lesson uses only one integer.

```cpp
#include <iostream>
int main() {
    int* sample = new int(9);
    std::cout << *sample << '\n';
    delete sample;
    sample = nullptr;
    std::cout << (sample == nullptr) << '\n';
}
```

The example prints `9` before deletion and `1` after the pointer is set to null. There are two things to track: the pointer variable and the integer it points to. `delete` ends the allocated integer's lifetime; the pointer variable still exists and can be assigned `nullptr`. Your starter already does both cleanup steps. Replace only the temporary value in `new int(0)`. The next lesson gives this cleanup responsibility to an object.

## Your Tasks

1. Initialize the dynamically allocated integer to `24`. Retain the supplied `delete` and null assignment: output should be `Seats: 24` and `Cleared: 1`.

Edit **main.cpp**, then press **Run** to inspect the Console. Press **Submit** to check your work. Keep the supplied probes in place.
