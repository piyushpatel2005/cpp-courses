---
title: "Share a Class Constant"
slug: "share-a-class-constant"
order: 6
language: "cpp"
runtime: "pyodide"
lesson_type: "coding"
summary: "Name a shared integer limit with a static const class member."
seo_title: "Share a Class Constant | C++ Programming"
seo_description: "Name a shared integer limit with a static const class member."
seo_keywords: ["C++14", "Classes and Objects", "Share a Class Constant"]
---

Some information describes the type rather than an individual object. Every small meeting room might have the same seat limit. Storing that unchanging limit in every object would obscure its meaning. A static data member belongs to the class rather than to each instance.

For a whole-number constant in C++14, write `static const int` and its initializer inside the class. `static` means shared at class level; `const` means the value cannot be assigned a different number. If it is public, callers can name it as `Room::limit`. The double colon selects a name from the class, without requiring an object.

There is one C++14 detail worth keeping explicit: a static const integer initialized inside the class can still need a definition outside it when used as an object, for example when bound to a reference. The example includes that definition, without repeating the initializer. Keeping it in the same source file works for all the uses here.

```cpp
#include <iostream>
class Room {
public:
    static const int limit = 12;
    bool fits(int guests) const { return guests <= limit; }
};
const int Room::limit;
int main() {
    Room sideRoom;
    std::cout << Room::limit << ' ' << sideRoom.fits(10) << '\n';
}
```

The example prints `12 1`: the class supplies the limit, and the object answers whether the group fits. Its short `fits()` checks only the upper bound and assumes a nonnegative guest count. The starter asks for a stricter check that rejects negative counts too.

Set `capacity` before completing `fits()`, because its check should use that constant rather than a second copy of the number. An item count is valid only when it meets both bounds. The supplied calls check the capacity itself, one above it, and a negative count. Naming a limit does not enforce it; the function must still compare its argument with that limit.

## Your Tasks

1. Set the shared `capacity` constant to `8`. The supplied class-name access should print `Capacity: 8`.
2. Make `fits()` return whether `items` is between zero and `capacity`, including both endpoints. The boundary probe should print `Fits: 1 0 0`.

Edit **main.cpp**, then press **Run** to inspect the Console. Press **Submit** to check your work. Keep the supplied probes in place.
