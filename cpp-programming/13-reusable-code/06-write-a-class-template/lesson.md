---
title: "Write a Class Template"
slug: "write-a-class-template"
order: 6
language: "cpp"
runtime: "pyodide"
lesson_type: "coding"
summary: "Use a type parameter to store and retrieve values in a reusable class."
seo_title: "Write a Class Template | C++ Programming"
seo_description: "Use a type parameter to store and retrieve values in a reusable class."
seo_keywords: ["C++14", "Reusable Code", "write a class template"]
---

A container needs to know what kind of value it holds. You have already supplied that information in `std::vector<int>`. A **class template** lets you define the same kind of choice for your own small class.

```cpp
#include <iostream>
template <typename T>
class Pair {
    T left;
    T right;
public:
    Pair(T a, T b) : left(a), right(b) {}
    T first() const { return left; }
};
int main() {
    Pair<int> counts(7, 9);
    std::cout << counts.first() << '\n';
}
```

The template line applies to the class declaration that follows it. `Pair<int>` is a concrete type: both its members are integers. `Pair<double>` would be a different concrete type with decimal members. The constructor inside the class is still named `Pair`; it does not repeat the angle brackets there.

In this C++14 course, spell out the type argument when declaring a class-template object. The function-template deduction from the previous lesson does not mean you can omit `<int>` from this class declaration.

The editor supplies a `Holder<T>` with one private value. Its completed constructor puts the argument into `value`. The getter should read that same member; the setter should replace it with `replacement`. You do not need separate methods for integers and strings because `T` stands for the chosen type throughout the class. `T{}` in the unfinished getter is value initialization: it gives zero for the integer probe and an empty string for the text probe, so the starter is safe. It is a placeholder, not the desired stored value.

The read-only getter has `const` after its parameter list. The setter does not, because assigning to `value` changes the object. The second Console probe reads through a separate supplied inspection method so it can reveal the setter's effect even before you complete the getter.

## Your Tasks

Edit **main.cpp**; the supplied Console probes already call your code.

1. Make `get` return the stored value. Expect `Stored: 8`.
2. Make `set` assign its argument to the stored value. Expect `Changed: New`.

Use **Run** to inspect the Console, then **Submit** to check your work.
