---
title: 'Exercise: Walk an Array of Records'
slug: exercise-array-of-structs
order: 6
language: c
lesson_type: coding
runtime: server
summary: Index an array of structs and read each selected member.
seo_title: 'Exercise: Walk an Array of Records | Learn C Programming'
seo_description: Index an array of structs and read each selected member.
seo_keywords:
- C programming
- exercise-array-of-structs
- workshop records
validation_rules:
- type: equals
  target: output
  value: 'Sheets: 9'
  message: 'Print Sheets: 9 on stdout (outer whitespace ignored).'
hints:
- Read stacks[i].sheets while i < 3.
---

# Exercise: Walk an Array of Records

The printer has blue, green, and red stacks of flyers. Add the sheet counts across all three records instead of entering the total by hand.

The starter uses `(void)name;` placeholders to avoid unused-variable warnings. These discard a value without changing it; they can remain while you add the requested code.

Edit `main.c`, use Run to inspect the output, then Submit to check your work.

The records, zero total, and final print are supplied.

## Your Task

1. Add a loop with index `i` that visits the three `stacks` records and adds `stacks[i].sheets` to `total`. The supplied print should change from `Sheets: 0` to `Sheets: 9`.

The last valid index is 2. A loop that reaches index 3 reads past the array.

Submit checks the final output, not the technique used. Follow the requested C steps even if a hard-coded print would match.
