---
title: "Compose Small Objects"
slug: "compose-small-objects"
order: 5
language: "cpp"
runtime: "pyodide"
lesson_type: "coding"
summary: "Build one class from a smaller object with a clear responsibility."
seo_title: "Compose Small Objects | C++ Programming"
seo_description: "Build one class from a smaller object with a clear responsibility."
seo_keywords: ["C++14", "Classes and Objects", "Compose Small Objects"]
---

A delivery charge has a parcel weight and a rate. Rather than store every detail in one class, a delivery object can contain a smaller weight object. This relationship is called **composition**: one object has another object as a member. The contained object is a real part of the enclosing object, not a separate global value.

A containing constructor initializes its object members in the same initializer list used for integer members. `Sign(int number) : label(number) {}` passes `number` to the constructor of the `Label` member. That member is constructed before the outer constructor body starts.

To use a contained object's public interface, select it with its member name, then use the dot as usual. Containment does not grant access to the smaller class's private fields: `Sign` asks `label.read()` for a value rather than reading `Label`'s private `code` directly. A const member function sees its contained members as read-only, so the reading functions on the smaller class should be const too. Keep the smaller class responsible for its own representation.

```cpp
#include <iostream>
class Label {
private:
    int code;
public:
    Label(int value) : code(value) {}
    int read() const { return code; }
};
class Sign {
private:
    Label label;
public:
    Sign(int number) : label(number) {}
    int number() const { return label.read(); }
};
int main() {
    Sign door(18);
    std::cout << door.number() << '\n';
}
```

The example prints `18`: `Sign::number()` asks its contained `Label` to read the code. Your `Delivery` similarly contains a `Weight`, whose implementation is already complete. First replace the temporary zero in `weight(0)` so the member receives the constructor's kilograms. Then calculate the charge by calling that member's public `kg()` function. The cost check depends on the initialization, so verify the kilograms line before working on the total.

## Your Tasks

1. Initialize the `weight` member from the `kg` constructor argument. The weight probe should print `Kilograms: 3`.
2. Return `weight.kg()` multiplied by `centsPerKg` from `cost()`. After task 1 the cost probe should print `Cost cents: 240`.

Edit **main.cpp**, then press **Run** to inspect the Console. Press **Submit** to check your work. Keep the supplied probes in place.
