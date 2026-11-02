---
title: "Plan Seating for a Workshop"
slug: "plan-seating"
order: 8
language: "cpp"
runtime: "pyodide"
lesson_type: "coding"
summary: "Apply counting and accumulation to a small seating plan."
seo_title: "Plan Seating for a Workshop | C++ Programming"
seo_description: "Apply counting and accumulation to a small seating plan."
seo_keywords: ["C++", "loops", "plan seating"]
---

A workshop has four rows. Row 1 holds 3 chairs, row 2 holds 4, row 3 holds 5, and row 4 holds 6. You will calculate the room capacity and separately count the rows reserved for an early-arrival group.

This is a small planning program, not a drawing of the room. There is no need to create every chair label. For a total, one contribution per row is enough. With `row` starting at 1, the expression `row + 2` gives that row's chair count.

Keep the accumulator outside the loop so earlier contributions survive. Inside, add the current row's contribution rather than replacing the total with it. For comparison, a stand with three shelves holding 2, 4, and 6 boxes could add `shelf * 2` on each iteration. The same running-total pattern works even though the contribution formula differs.

The reserved-row calculation is independent: inspect row numbers 1 through 4 and count only those at most 2. Use a condition inside a loop to decide when to update `reservedRows`. Both output lines are supplied so you can focus on the calculations rather than formatting.

The two loops count different things. Capacity adds the number of chairs in each row; `reservedRows` adds one for each row that meets the condition. Do not add chair counts to the row counter. You can finish and check either loop independently because each has its own accumulator and output line.

## Your Tasks

1. Use a loop over rows 1 through 4 to add `row + 2` to `capacity`. Expect `Capacity: 18`.
2. Use a separate loop over rows 1 through 4 and an `if` condition to count rows at most 2 in `reservedRows`. Expect `Reserved rows: 2`.

Edit **main.cpp**, press **Run** to inspect the Console, then **Submit** to check your work.
