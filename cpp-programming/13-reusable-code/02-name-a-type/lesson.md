---
title: "Name a Type"
slug: "name-a-type"
order: 2
language: "cpp"
runtime: "pyodide"
lesson_type: "coding"
summary: "Use a C++ type alias to make a collection and its purpose easier to read."
seo_title: "Name a Type | C++ Programming"
seo_description: "Use a C++ type alias to make a collection and its purpose easier to read."
seo_keywords: ["C++14", "Reusable Code", "name a type"]
---

A useful name can explain what a type represents. `std::vector<std::string>` tells you how values are stored, but not why the program stores them. An **alias** gives an existing type another name without creating a different kind of value.

```cpp
#include <iostream>
#include <string>
#include <vector>
using Route = std::vector<std::string>;
int main() {
    Route stops = {"Park", "Museum"};
    std::cout << stops.size() << '\n';
}
```

Read `using Route = ...;` as “Route is another name for this type.” The semicolon finishes the alias declaration. Afterward, `Route` can appear wherever its underlying vector type could appear: variable declarations, function parameters, and return types. The methods are still vector methods. No wrapper object or automatic validation is added.

The editor already defines `ReadingList`. Its alias is deliberately provided so you can concentrate on using the name consistently. First, return a reading list from `makeList`. Then complete `firstTitle`, which receives a list through that alias. Check whether the list is empty before reading its first element; an empty vector has no first title to return. A `const ReadingList&` parameter means a read-only reference to that vector, just as a `const std::vector<std::string>&` would.

An alias is not a barrier between concepts. If `Cents` and `Minutes` both name `int`, C++ still lets them mix. Use aliases for readable vocabulary and reduced repetition; use a class when values need enforced rules or genuinely distinct types. Here the benefit is that a function signature can say “reading list” instead of repeating the storage details.

## Your Tasks

Edit **main.cpp**; the supplied Console probes already call your code.

1. Return a `ReadingList` containing `River`, `Garden`, and `Trail` from `makeList`. Expect `Count: 3`.
2. Complete `firstTitle`: return `"none"` for an empty list; otherwise return its first title. The independent samples print `First: Harbor` and `Empty first: none`.

Use **Run** to inspect the Console, then **Submit** to check your work.
