---
title: "Print a Badge Record"
slug: exercise-struct-argument
order: 8
language: c
lesson_type: coding
runtime: server
summary: Pass a small struct by value to a printing function.
seo_title: "Print a Badge Record | Learn C Programming"
seo_description: Pass a small struct by value to a printing function.
seo_keywords:
- C programming
- exercise-struct-argument
- workshop records
validation_rules:
- type: equals
  target: output
  value: 'Badge 12: Ari'
  message: 'Print Badge 12: Ari on stdout (outer whitespace ignored).'
hints:
- Use badge.number and badge.name inside the supplied function.
---

# Print a Badge Record

Ari has been assigned badge 12. The supplied `main` already creates the badge and calls `print_badge`. Complete that function so it prints the member values from its own record parameter.

Edit the function body in `main.c`. Its `(void)badge;` placeholder suppresses an unused-variable warning without changing the record. Replace it with the print, then Run and Submit.

## Your Task

1. Replace the placeholder in `print_badge` with a print of its parameter's members, using `Badge %d: %s\n`. Run to check `Badge 12: Ari`.

The supplied call passes the existing badge; the parameter is a copy of that record.

Submit checks the final output, not the technique used. Follow the requested C steps even if a hard-coded print would match.
