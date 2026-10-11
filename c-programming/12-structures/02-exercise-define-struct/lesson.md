---
title: 'Exercise: Define a Supply Record'
slug: exercise-define-struct
order: 2
language: c
lesson_type: coding
runtime: server
summary: Define a struct to group related fields.
seo_title: 'Exercise: Define a Supply Record | Learn C Programming'
seo_description: Define a struct to group related fields.
seo_keywords:
- C programming
- exercise-define-struct
- workshop records
validation_rules:
- type: equals
  target: output
  value: 'Thread: 6'
  message: 'Print Thread: 6 on stdout (outer whitespace ignored).'
hints:
- The type declaration goes above main; remember its final semicolon.
---

# Exercise: Define a Supply Record

The sewing table has six spools of thread. Give that supply a record so its label and quantity travel together.

Edit `main.c`, use Run to inspect the output, then Submit to check your work.

## Your Tasks

1. Above `main`, declare `struct Supply` with members `const char *label` and `int units`, in that order. End the declaration with a semicolon.
2. In `main`, initialize a `struct Supply` named `spool` with `"Thread"` and `6`.
3. Print the stored members as `Thread: 6` followed by a newline. Use `%s` for the label and `%d` for the units.

Check that you declared the type above `main`; two separate variables will not satisfy the `struct Supply` requirement.

Submit checks the final output, not the technique used. Follow the requested C steps even if a hard-coded print would match.
