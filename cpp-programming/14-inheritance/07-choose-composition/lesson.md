---
title: "Choose Composition"
slug: "choose-composition"
order: 7
language: "cpp"
runtime: "pyodide"
lesson_type: "coding"
summary: "Model a has-a relationship by delegating to a member object rather than inheriting."
seo_title: "Choose Composition | C++ Programming"
seo_description: "Model a has-a relationship by delegating to a member object rather than inheriting."
seo_keywords: ["C++14", "Inheritance and Polymorphism", "choose composition"]
---

Inheritance is not the only way to reuse a class. If one object **has a** useful component rather than **is a** specialized version of it, store that component as a member. This is composition.

```cpp
#include <iostream>
class Counter {
    int count = 0;
public:
    void add() { ++count; }
    int value() const { return count; }
};
class Gate {
    Counter visitors;
public:
    void enter() { visitors.add(); }
    int total() const { return visitors.value(); }
};
int main() {
    Gate gate;
    gate.enter();
    std::cout << gate.total() << '\n';
}
```

A gate has a visitor counter; it is not itself a kind of counter. The private member keeps counting details inside `Gate`. Its public methods delegate appropriate work to that component. Callers use meaningful gate operations instead of automatically gaining every operation a base class might expose.

Composition also gives a straightforward lifetime relationship. The member is constructed as part of its containing object and destroyed with it. No extra allocation or ownership pointer is needed just because two classes collaborate.

The task models a library desk that has a lending counter. The counter class is already complete; only the desk's delegation is unfinished. Inside `LibraryDesk`, use the member named `loans`. Calling its `record` method updates the counter already stored in that desk; creating a new local counter would lose the update. The supplied `inspect` method shows that stored count even while your `total` method is unfinished.

Choose public inheritance when substituting the derived object for a base object makes sense and preserves the base's promises. Choose composition when an implementation needs a helper, a policy, or stored parts. Neither relationship is automatically better; the meaning of the objects should drive the choice.

## Your Tasks

Edit **main.cpp**; the supplied Console probes already call your code.

1. Make `LibraryDesk::lend` call the member counter’s `record` method. Expect `Recorded: 2`.
2. Make `LibraryDesk::total` return the member counter’s total. The independent new desk prints `Empty total: 0`.

Use **Run** to inspect the Console, then **Submit** to check your work.
