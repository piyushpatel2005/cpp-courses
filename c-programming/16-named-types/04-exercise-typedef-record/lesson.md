---
title: 'Exercise: Alias a Record Type with typedef'
slug: exercise-typedef-record
order: 4
language: c
lesson_type: coding
runtime: server
summary: Give a struct type a short alias using typedef.
seo_title: 'Exercise: Alias a Record Type with typedef | Learn C Programming'
seo_description: Give a struct type a short alias using typedef.
seo_keywords:
- C programming
- exercise-typedef-record
- workshop records
validation_rules:
- type: equals
  target: output
  value: 'Ribbon: 4 meters'
  message: 'Print Ribbon: 4 meters on stdout (outer whitespace ignored).'
hints:
- "Initialize the object in member order: label first, then meters."
---

# Exercise: Alias a Record Type with typedef

The ribbon ledger needs a type for entries with a label and a length in meters. The starter names that type `RibbonRecord`; give its example entry the correct values.

Edit `main.c`, use Run to inspect the output, then Submit to check your work.

The `RibbonRecord` type alias and print call are supplied. Its members are `const char *label` and `int meters`.

## Your Task

1. Initialize `ribbon` with `"Ribbon"` and `4` instead of its placeholder values. Run to check `Ribbon: 4 meters`. Use the alias directly, without putting `struct` before it.

The alias names the type. The initialized `ribbon` object holds the actual label and length.

Submit checks the final output, not the technique used. Follow the requested C steps even if a hard-coded print would match.
