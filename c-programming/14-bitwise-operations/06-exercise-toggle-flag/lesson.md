---
title: 'Exercise: Toggle a Warning Flag'
slug: exercise-toggle-flag
order: 6
language: c
lesson_type: coding
runtime: server
summary: Toggle exactly one unsigned flag using XOR.
seo_title: 'Exercise: Toggle a Warning Flag | Learn C Programming'
seo_description: Toggle exactly one unsigned flag using XOR.
seo_keywords:
- C programming
- exercise toggle flag
- C beginner exercises
validation_rules:
- type: equals
  target: output
  value: 'Flags: 2'
  message: Check the complete printed output and line order.
hints:
- XOR with the one-bit warning mask flips that bit and leaves others unchanged.
---
# Switch off the warning indicator

The panel's value is 3, or `0011` in the low four bits. The warning occupies the lowest bit, worth 1. Flip that bit with XOR and leave the next bit on. OR would not help here: it would keep the warning on.

The starter uses `(void)name;` placeholders to avoid unused-variable warnings. These discard a value without changing it; they can remain while you add the requested code.

Edit `main.c`, use Run to inspect the output, then Submit to check your work.

The print call is supplied and initially shows `Flags: 3`.

## Your Task

1. Toggle `warning` in `flags` with `^` or `^=` before the print. Run to check `Flags: 2`; do not assign that number directly.

Submit checks the final output, not the technique used. Follow the requested C steps even if a hard-coded print would match.
