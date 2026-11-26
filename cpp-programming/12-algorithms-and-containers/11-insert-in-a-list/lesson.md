---
title: "Insert in a List"
slug: "insert-in-a-list"
order: 11
language: "cpp"
runtime: "pyodide"
lesson_type: "coding"
summary: "Insert before a known list position without numeric indexing."
seo_title: "Insert in a List | C++ Programming"
seo_description: "Insert before a known list position without numeric indexing."
seo_keywords: ["C++14", "Algorithms and Containers", "Insert in a List"]
---

A linked list stores a sequence as separate nodes connected to their neighbors. `std::list<T>`, from `<list>`, provides this structure. It can insert before a known iterator position without shifting the other elements as a vector insertion may need to do. The insertion takes constant time once you have the position, but finding it with `std::find` may require visiting every element. Choosing a list does not make the whole search-and-insert operation constant time.

List iterators can move forward with `++` and backward with `--` when a valid previous position exists. They do not support jumping with `position + 2`, and a list has no numeric `operator[]`. To reach a position, walk from an endpoint or use an algorithm such as `std::find`. The familiar `begin()` and `end()` still describe a half-open range.

`items.insert(position, value)` inserts a new element immediately before `position` and returns an iterator to the inserted element. Inserting does not invalidate iterators to the existing list elements. You may ignore the returned iterator if you do not need it. Inserting before `end()` appends, and does not require dereferencing that past-the-end position.

```cpp
#include <iostream>
#include <list>
int main() {
    std::list<int> stations{10, 30};
    auto position = stations.begin();
    ++position;
    stations.insert(position, 20);
    for (int station : stations) { std::cout << station << '\n'; }
}
```

The example prints `10`, `20`, and `30`. Inserting before `position` does not move that iterator to the new element: it still refers to `30`. Your starter obtains its position with the `std::find` algorithm you used on a vector. The guard confirms that `Serve` exists. Insert the missing step inside that guard, then let the supplied traversal display the whole sequence.

## Your Tasks

1. Inside the supplied guard, insert `"Cook"` before `position`. The sequence should print `Steps: Prepare Cook Serve`.

Edit **main.cpp**, then press **Run** to inspect the Console. Press **Submit** to check your work. Keep the supplied probes in place.
