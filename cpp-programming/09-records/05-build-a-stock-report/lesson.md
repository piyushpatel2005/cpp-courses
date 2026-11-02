---
title: "Report Stock by Record and State"
slug: build-a-stock-report
order: 5
language: cpp
runtime: pyodide
lesson_type: coding
summary: "Combine structs, scoped enums, and read-only collection helpers."
seo_title: "Report Stock by Record and State | C++ Programming"
seo_description: "Combine structs, scoped enums, and read-only collection helpers."
seo_keywords: ["C++", "build a stock report", "Structs and Enumerations"]
---

A useful stock report distinguishes units available now from units still on order. This practical combines three ideas you have already used: records group related fields, an enumeration names a state, and a vector stores many records.

Each supplied `Item` has `name`, `units`, and `state` fields. The fixed catalog contains Pens with eight ready units, Pads with three ordered units, and Clips with five ready units. Ordered units are not included in the ready-unit total. Counting ordered records is a different measure from counting their units.

The two reporting functions borrow the catalog through `const std::vector<Item>&`, so neither should modify it. Their range loops use `const Item&` to inspect each record without copying it. These references remain valid because the catalog stays alive and no function changes its length.

For comparison, a report of seats in available rooms might accumulate only matching records:

```cpp
#include <vector>
#include <iostream>
struct Room {
    int seats;
    bool open;
};
int main() {
    std::vector<Room> rooms{{6, true}, {4, false}};
    int usable = 0;
    for (const Room& room : rooms) {
        if (room.open) {
            usable += room.seats;
        }
    }
    std::cout << usable << '\n';
}
```

That example prints `6`: a condition selects records before their field values contribute to the total. Your report uses a comparison with `StockState::ready` instead of a boolean field.

In `readyUnits`, a matching record contributes its unit count. In `orderedItems`, a matching record contributes just one, however many units it contains. That is the difference between counting stock and counting entries. Put each condition inside its supplied loop. The totals already start at zero and are returned after the loop, so an empty catalog needs no special branch.

## Your Tasks

1. In `readyUnits`, add `item.units` only for records whose state is `StockState::ready`. Expect `Ready units: 13`.
2. In `orderedItems`, increment `count` once for each `StockState::ordered` record. Expect `Ordered items: 1`.

Edit **main.cpp**, then select **Run** to inspect the Console. Select **Submit** to check your completed tasks.

Compare the two results before moving to the quiz: the first counts ready units, while the second counts records still on order. The same catalog supports both without mixing their units of measure.
