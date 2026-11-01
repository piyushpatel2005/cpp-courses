---
title: 'Exercise: Include the Right Header'
slug: exercise-include-header
order: 2
language: c
lesson_type: coding
runtime: server
summary: Include string.h to declare strlen.
seo_title: 'Exercise: Include the Right Header | Learn C Programming'
seo_description: Include string.h to declare strlen.
seo_keywords:
- C programming
- exercise-include-header
- workshop records
validation_rules:
- type: equals
  target: output
  value: 'Label length: 4'
  message: 'Print Label length: 4 on stdout (outer whitespace ignored).'
hints:
- Include string.h before main, then use strlen with %zu.
---

# Exercise: Include the Right Header

The storage team calls its tag `Bins`. Ask `strlen` for its length instead of putting the number 4 directly in the print statement.

The starter uses `(void)name;` placeholders to avoid unused-variable warnings. These discard a value without changing it; they can remain while you add the requested code.

Edit `main.c`, use Run to inspect the output, then Submit to check your work.

The starter prints a placeholder length of zero.

## Your Task

1. Enable the length calculation: include `<string.h>` above `main`, then replace the zero initializer of `length` with `strlen(label)`. The supplied `%zu` print should now show `Label length: 4`.

Add the header first, then change the initializer and Run. Submit checks the finished output as one result; it does not grade the header and calculation separately.

Put the include above `main` so the compiler sees the `strlen` declaration before the call.

Submit checks the final output, not the technique used. Follow the requested C steps even if a hard-coded print would match.
