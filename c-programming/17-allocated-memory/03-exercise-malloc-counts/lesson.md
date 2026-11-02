---
title: 'Exercise: Store Three Repair Counts'
slug: exercise-malloc-counts
order: 3
language: c
lesson_type: coding
runtime: server
summary: Check malloc, initialize all elements, compute a sum, and release the allocation.
seo_title: 'Exercise: Store Three Repair Counts | Learn C Programming'
seo_description: Check malloc, initialize all elements, compute a sum, and release the allocation.
seo_keywords:
- C programming
- exercise malloc counts
- C beginner exercises
validation_rules:
- type: equals
  target: output
  value: 'Repairs: 14'
  message: "Expected Repairs: 14. Add the three array values after initializing them."
hints:
- Call malloc(n * sizeof *counts), check for NULL, assign each count, then free(counts).
---

# Keep three counts until the report is printed

A repair report needs the counts 2, 5, and 7. The supplied code already handles allocation failure, printing, and cleanup. Your work is to request the right storage and fill it.

The unfinished starter exits with status 1 because its pointer is `NULL`. It does not print a report; the course runner may show an exit-status message instead. That is the supplied safety check working, not a compiler error.

Edit `main.c`, then use **Run** to inspect the result and **Submit** to compare it with the expected output.

The supplied `(void)n;` line tells the compiler that `n` is intentionally unused while you work. It does not change `n` or allocate anything; you may leave it in place after adding the allocation.

## Your Task

1. Allocate and fill the report: replace `NULL` in the declaration of `counts` with `malloc(n * sizeof *counts)`, then replace the three zero element values with 2, 5, and 7 in order. Leave the failure check immediately after the allocation. The supplied sum should print `Repairs: 14`.

First complete the allocation and Run: the supplied zero assignments keep the report safe, but unfinished. Then replace the element values and Run again. These are two stages of one output check, not separately graded tasks.

The check compares the complete output, ignoring whitespace at the beginning and end. It does not inspect your source or prove memory safety. Follow the requested function calls and review the code as well as the result.

Work in order. With only the allocation completed, the program can run safely but the final-output check will not pass yet. Keep the supplied `NULL` check and `free` call: correct printed numbers alone cannot show that storage was handled safely.
