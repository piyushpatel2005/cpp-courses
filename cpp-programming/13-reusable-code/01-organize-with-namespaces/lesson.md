---
title: "Organize with Namespaces"
slug: "organize-with-namespaces"
order: 1
language: "cpp"
runtime: "pyodide"
lesson_type: "coding"
summary: "Keep related C++ functions together and select them with qualified names."
seo_title: "Organize with Namespaces | C++ Programming"
seo_description: "Keep related C++ functions together and select them with qualified names."
seo_keywords: ["C++14", "Reusable Code", "organize with namespaces"]
---

Two parts of a program may both need a function called `label`. Renaming every function with a long prefix works, but C++ provides a clearer grouping: a **namespace**. A namespace holds declarations under a name. It is not an object, so you do not construct an instance before using it.

## Give a name a home

```cpp
#include <iostream>
namespace workshop {
    int seats() { return 12; }
}
int main() {
    std::cout << workshop::seats() << '\n';
}
```

The braces surround the namespace's contents. `workshop::seats` is a **qualified name**: the `::` scope operator says where to look for `seats`. You have already used this notation in `std::cout` and `std::string`; those library names belong to `std`. A namespace can contain types and constants as well as functions. It can also be reopened later in the same file.

In the editor, `morning` and `evening` each contain a `places` function. These are two separate functions even though their short names match. The variables in `main` currently hold zero. The output lines print those variables, so you can leave the printing code alone. Replace those numbers with qualified calls so the report gets its information from the appropriate group.

Keep the qualification at each call. A broad `using namespace` directive can make short names convenient, but it also makes collisions easier as a program grows. Explicit names show the reader which group supplies a value without searching the whole file.

## Your Tasks

Edit **main.cpp**; the supplied Console probes already call your code.

1. Initialize `morningPlaces` by calling `morning::places()`. Expect `Morning: 18`.
2. Initialize `eveningPlaces` by calling `evening::places()`. Expect `Evening: 24`.

Use **Run** to inspect the Console, then **Submit** to check your work.
