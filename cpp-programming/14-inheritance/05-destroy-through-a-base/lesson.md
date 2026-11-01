---
title: "Destroy Through a Base"
slug: "destroy-through-a-base"
order: 5
language: "cpp"
runtime: "pyodide"
lesson_type: "coding"
summary: "Use a virtual destructor when a base pointer owns a derived object."
seo_title: "Destroy Through a Base | C++ Programming"
seo_description: "Use a virtual destructor when a base pointer owns a derived object."
seo_keywords: ["C++14", "Inheritance and Polymorphism", "destroy through a base"]
---

Virtual calls are only part of a polymorphic class's contract. Destruction must also reach the actual object's derived part when ownership uses a base pointer. A virtual base destructor makes that path safe.

```cpp
#include <iostream>
#include <memory>
class Resource {
public:
    virtual ~Resource() { std::cout << "Resource ends\n"; }
};
class Display : public Resource {
public:
    ~Display() override { std::cout << "Display ends\n"; }
};
int main() {
    std::unique_ptr<Resource> item = std::make_unique<Display>();
}
```

The owner has type `unique_ptr<Resource>`, but the allocated object is a `Display`. When the owner leaves scope, the virtual destructor starts destruction at `Display`. The base part is destroyed afterward. You do not call either destructor yourself, and you do not write a separate `delete` alongside the smart pointer.

Deleting a derived object through a base pointer without the appropriate virtual destructor can cause undefined behavior. We do not run such a broken example. The starter already has the required virtual destructor; your work is to choose the derived type that it will own safely.

The empty `unique_ptr` starter owns nothing and is valid. Replace its initializer with `std::make_unique<ReadingSession>()`. `make_unique` creates the derived object and returns its owner. Initializing the base-typed owner transfers that ownership, leaving the actual object a `ReadingSession`. Unlike copying into a base value, this does not slice off the derived part. Both classes' destructors print short messages so the lifetime is observable.

A nested scope in `main` provides a clear endpoint. Its closing brace releases the owner before the final message. This connects virtual destruction to the RAII rule you already know: cleanup follows the lifetime of the owning object.

## Your Tasks

Edit **main.cpp**; the supplied Console probes already call your code.

1. Initialize the base-typed owner with `std::make_unique<ReadingSession>()`. The Console should show `Begin`, `Reading cleanup`, `Base cleanup`, and `End` in that order.

Use **Run** to inspect the Console, then **Submit** to check your work.
