---
title: "Keep Borrowed Access Within Its Lifetime"
slug: respect-object-lifetimes
order: 7
language: cpp
runtime: pyodide
lesson_type: informational
summary: "Recognize lifetime boundaries and avoid invalid references and pointers."
seo_title: "Keep Borrowed Access Within Its Lifetime | C++ Programming"
seo_description: "Recognize lifetime boundaries and avoid invalid references and pointers."
seo_keywords: ["C++", "respect object lifetimes", "References and Pointers"]
---

A pointer or reference does not keep an ordinary local object alive. It gives access to an object that must already exist. Think of this as **borrowed access**: the borrowing code is responsible for staying within the object's lifetime.

A local variable normally lives until execution leaves its enclosing block. A function's local variable therefore cannot safely be returned by pointer or reference for later use. Returning its value is different: the result is a separate value that the caller can keep.

```cpp
#include <iostream>
int startingCount() {
    int count = 6;
    return count;
}
int main() {
    int saved = startingCount();
    const int* view = &saved;
    std::cout << *view << '\n';
}
```

This safe example prints `6`. `saved` is alive when `view` is used. The local `count` inside the function has already gone away, but no pointer to it escaped. The function returned a value, not borrowed access.

## When a collection changes

A vector may move its elements to new storage as it grows. If that happens, pointers and references to the previous element locations are invalid, even though the vector variable itself is still alive. Removing an element also ends that element's lifetime. Do not keep and use an old pointer to a removed element.

A simple safe pattern is to finish structural changes first and then obtain any pointer or reference you need. For an element you will revisit, keeping an index can be useful, but validate it against the current size before accessing the vector again. An index is not a permanent identity if earlier elements are removed or reordered.

```cpp
#include <vector>
#include <iostream>
int main() {
    std::vector<int> counts{3};
    counts.push_back(8);
    const int& first = counts[0];
    std::cout << first << '\n';
}
```

Here the reference is acquired after growth, and no later structural change occurs before the read. The printed value is `3`.

## A null check is not a lifetime check

A **dangling** pointer refers to an object whose lifetime has ended. It does not automatically turn into `nullptr`. Comparing such a saved pointer with null is not a way to establish that the former target is still alive. Arrange your code so it never uses that pointer after the target ends instead.

When you read a pointer or reference in a program, trace it back to the object it identifies. Then check whether execution can leave that object's block, or change its collection's storage, before the access happens. A null check cannot answer those questions. Keep borrowed access short: use it while the target is known to be alive, and return a value when the caller needs to keep a local calculation's result. Later ownership lessons will cover objects that need a different lifetime.

The diagram shows the other lifetime boundary: leaving a block rather than changing a collection. Follow the target's lifetime, not just the pointer variable's scope.

![An Address Does Not Extend Lifetime.](respect-object-lifetimes-example.svg)

The pointer outlives the object in the inner block. Its old address must not be used to read or write that object after the closing brace.
