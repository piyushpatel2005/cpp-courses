---
title: 'Exercise: Pass a Record to a Function'
slug: exercise-struct-argument
order: 8
language: c
lesson_type: coding
runtime: server
summary: Pass a small struct by value to a printing function.
seo_title: 'Exercise: Pass a Record to a Function | Learn C Programming'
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

# Exercise: Pass a Record to a Function

Ari has been assigned badge 12. Have `main` set up the badge and let a separate function print its details.

The starter uses `(void)name;` placeholders to avoid unused-variable warnings. These discard a value without changing it; they can remain while you add the requested code.

Edit `main.c`, use Run to inspect the output, then Submit to check your work.

The function signature and call are supplied. Its body has a placeholder that does nothing.

## Your Task

1. Replace the placeholder in `print_badge` with a print of its parameter's members, using `Badge %d: %s\n`. Run to check `Badge 12: Ari`.

The supplied call passes the existing badge; the parameter is a copy of that record.

Submit checks the final output, not the technique used. Follow the requested C steps even if a hard-coded print would match.
