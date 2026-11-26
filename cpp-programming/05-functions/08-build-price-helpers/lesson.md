---
title: "Build Price Helpers"
slug: "build-price-helpers"
order: 8
language: "cpp"
runtime: "pyodide"
lesson_type: "coding"
summary: "Separate subtotal arithmetic from a conditional delivery charge."
seo_title: "Build Price Helpers | C++ Programming"
seo_description: "Separate subtotal arithmetic from a conditional delivery charge."
seo_keywords: ["C++", "functions", "build price helpers"]
---

A small order calculator is easier to read when each helper answers one question. One helper will calculate the items' subtotal. A second will decide the delivery charge from a supplied subtotal.

All amounts are integer cents. `itemsCents(quantity, unitCents)` should multiply its two parameters. `deliveryCents(subtotalCents)` should return 0 for a subtotal of at least 2000 cents and 150 otherwise. The boundary belongs to the free-delivery case, so use `>=`, not `>`.

A function can contain an `if` just as `main` can. A matching branch may return immediately. For example, a helper deciding a small-group discount could return 50 when a group has at least 8 people and return 0 after the `if`. Once a `return` executes, that call is finished; execution does not continue to the next return statement.

Each path through an `int`-returning helper must provide a result. The return after the `if` handles calls whose condition was false; calls that already returned never reach it. Do not leave the fallback path without a return. Unlike the special entry function `main`, these helpers cannot simply reach the closing brace without returning a value.

The supplied calls keep the two tasks independent. The delivery helper receives literal subtotals rather than the unfinished result of `itemsCents`, so you can test its rule even if the first helper is still incomplete. In a larger caller, the subtotal result could be passed into the delivery helper.

Work inside the two helper bodies and leave the supplied calls in place. In `deliveryCents`, replace the temporary `return -1;` with the complete decision: one path for free delivery and one for the fee. Check the boundary call as well as the small order. An order exactly at the threshold must take the free-delivery path.

## Your Tasks

1. Make `itemsCents` return the quantity multiplied by the unit price. Expect `Items: 1300`.
2. Implement the delivery rule in `deliveryCents`: return 0 at or above 2000 cents, otherwise 150. Expect `Delivery small: 150` and `Delivery boundary: 0`.

Edit **main.cpp**, press **Run** to inspect the Console, then **Submit** to check your work.
