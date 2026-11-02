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

## Your Task

1. Create and print a supply record: define `struct Supply` above `main` with `const char *label` and `int units` in that order, initialize `spool` with `"Thread"` and `6` inside `main`, then print its members as `Thread: 6` followed by a newline. Use `%s` for the label and `%d` for the units.

Build it in that order: type definition, initialized object, then print. Remember the semicolon after the type definition. Run after the print is in place; Submit checks the complete label as one result, not separate credit for these stages.

Check that you declared the type above `main`; two separate variables will not satisfy the `struct Supply` requirement.

Submit checks the final output, not the technique used. Follow the requested C steps even if a hard-coded print would match.
