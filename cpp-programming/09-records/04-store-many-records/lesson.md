---
title: "Keep a Collection of Records"
slug: store-many-records
order: 4
language: cpp
runtime: pyodide
lesson_type: coding
summary: "Store structs in a vector and traverse records by const reference."
seo_title: "Keep a Collection of Records | C++ Programming"
seo_description: "Store structs in a vector and traverse records by const reference."
seo_keywords: ["C++", "store many records", "Structs and Enumerations"]
---

Once a struct represents one item, a vector of that type represents a whole stock list. `std::vector<Item>` uses the record type where earlier vectors used `int`. Each element now has named fields rather than being just one number.

```cpp
#include <string>
#include <vector>
#include <iostream>
struct Session {
    std::string title;
    int seats;
};
int main() {
    std::vector<Session> sessions{{"Art", 5}, {"Music", 8}};
    sessions.push_back(Session{"Drama", 3});
    for (const Session& session : sessions) {
        std::cout << session.title << '\n';
    }
}
```

The outer braces initialize the vector. Each inner pair initializes one complete record in field order. `Session{"Drama", 3}` explicitly constructs another record value for `push_back`. The resulting list contains three session records, and the loop prints their titles in order.

Read `const Session& session` as “a read-only reference to the current session.” The `&` avoids copying the whole record on each visit, and `const` prevents changing the record through that name. Without either word or symbol, `Session session` would instead be a per-iteration copy. Both are valid; the reference form is useful when records contain strings or other larger values.

If you need a particular element, `sessions[0].title` first selects the record at index zero, then selects its title member. The usual boundary check still applies: the record must exist before you access one of its fields.

The starter uses two separate vectors. Append the new arrival before the first output line; its name and unit count should stay together in one `Item`. Then read `catalog` in the supplied loop, adding the current record's units to `total`. Neither operation needs an index. Keep the append outside any traversal of `arrivals`, because growing a vector can invalidate the positions a range loop uses.

## Your Tasks

1. Append `Item{"Folders", 6}` to `arrivals` using `push_back`. Expect `Arrivals: 2 Folders 6`.
2. Accumulate `item.units` in `total` while reading `catalog`. Expect `Catalog units: 14`.

Edit **main.cpp**, then select **Run** to inspect the Console. Select **Submit** to check your completed tasks.
