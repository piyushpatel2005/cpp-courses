---
title: "Give a Value Another Name"
slug: another-name-for-a-value
order: 1
language: cpp
runtime: pyodide
lesson_type: coding
summary: "Use a reference to update an existing variable rather than a copy."
seo_title: "Give a Value Another Name | C++ Programming"
seo_description: "Use a reference to update an existing variable rather than a copy."
seo_keywords: ["C++", "another name for a value", "References and Pointers"]
---

Until now, assigning one integer to another has copied its value. A **reference** instead gives an existing object another name. In C++, an object is a value with storage; it does not have to be an instance of a user-defined class. An ordinary `int` variable is an object too.

```cpp
#include <iostream>
int main() {
    int tickets = 8;
    int copy = tickets;
    int& alias = tickets;
    alias += 2;
    std::cout << tickets << '\n';
    std::cout << copy << '\n';
}
```

The output is `10`, then `8`. `copy` owns a separate integer. `alias` refers to the same integer as `tickets`, so writing through `alias` changes what `tickets` reads. The `&` beside the type in `int& alias` means “reference to int.” It is part of this declaration, not an arithmetic operation.

Initialize a reference when you declare it, using an existing suitable object. The reference remains attached to that object; assignment through the reference changes the value, not the attachment. If you later wrote `alias = copy`, it would copy the number eight into `tickets`. It would not make `alias` refer to `copy`.

The original object must remain alive for every use of its reference. Here both are local to the same `main` function, and the integer is declared first, so all shown uses are valid. You will study lifetime boundaries after learning pointers.

Run the starter before editing it: `restock` changes, but the output reads `units`, which is still a separate integer. Change the declaration of `restock` so it becomes another name for `units`. Keep the existing increment and output in place. Their behavior will show the difference between updating a copy and updating the original object.


The diagram uses `count` and `alias` to separate the number of names from the number of integer objects.

![Two Names, One Object.](another-name-for-a-value-example.svg)

Both names identify the same `int` object. Assigning 9 through `alias` changes the value read through `count`; it does not rebind the reference.

## Your Tasks

1. Declare `restock` as an `int&` reference to `units` instead of a copy. Expect `Units after restock: 13`.

Edit **main.cpp**, then select **Run** to inspect the Console. Select **Submit** to check your completed tasks.
