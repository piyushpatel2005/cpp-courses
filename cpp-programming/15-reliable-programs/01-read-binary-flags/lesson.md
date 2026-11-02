---
title: "Read Binary Flags"
slug: "read-binary-flags"
order: 1
language: "cpp"
runtime: "pyodide"
lesson_type: "coding"
summary: "Inspect individual permission bits with unsigned masks and bitwise AND."
seo_title: "Read Binary Flags | C++ Programming"
seo_description: "Inspect individual permission bits with unsigned masks and bitwise AND."
seo_keywords: ["C++14", "Reliable Small Programs", "read binary flags"]
---

Several yes-or-no settings can share one unsigned integer. Each bit represents a separate flag. This is useful for compact permissions or options, but only when the bit positions have clear names.

C++14 binary literals begin with `0b`. In the low three positions, `0b001u` is one, `0b010u` is two, and `0b100u` is four. The `u` suffix requests an unsigned integer. A **mask** selects a particular bit. Bitwise AND, written `&`, keeps a bit only when it is set in both operands.

```cpp
#include <iostream>
int main() {
    constexpr unsigned int visible = 0b001u;
    unsigned int options = 0b101u;
    bool shown = (options & visible) != 0;
    std::cout << std::boolalpha << shown << '\n';
}
```

The parentheses group the bitwise operation before comparing its result with zero. `std::boolalpha` makes later booleans print as `true` or `false`. A nonzero intersection means the selected bit is present. Testing `options == visible` would ask a different question: whether the entire setting equals that one mask, with no other bits set.

Do not confuse bitwise `&` with logical `&&`. The former combines bit positions in integers; the latter combines truth conditions and short-circuits evaluation. Here the small unsigned values avoid signed-bit representation concerns.

The editor defines borrowing and editing permissions. Read the supplied `0b101u` from right to left: the borrow bit is set, the edit bit is clear, and another bit is set. That extra bit is why equality with the borrow mask would give the wrong answer. Complete the two checks rather than comparing the whole integer against a single permission. The probes already format booleans, so each edit has a visible result without extra output work.

## Your Tasks

Edit **main.cpp**; the supplied Console probes already call your code.

1. Set `canBorrow` by checking the `borrow` bit with `&` and a comparison to zero. Expect `Borrow: true`.
2. Set `canEdit` by checking the `edit` bit the same way. Expect `Edit: false`.

Use **Run** to inspect the Console, then **Submit** to check your work.
