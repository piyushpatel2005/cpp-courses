---
title: 'Exercise: Check an Equipment Flag'
slug: exercise-check-flag
order: 2
language: c
lesson_type: coding
runtime: server
summary: Use a one-bit unsigned mask to report whether a flag is set.
seo_title: 'Exercise: Check an Equipment Flag | Learn C Programming'
seo_description: Use a one-bit unsigned mask to report whether a flag is set.
seo_keywords:
- C programming
- exercise check flag
- C beginner exercises
validation_rules:
- type: equals
  target: output
  value: 'Inspected: 1'
  message: Check the complete printed output and line order.
hints:
- Use (flags & inspection) != 0u; cast the comparison to unsigned int for %u.
---
# Check the inspection bit

The equipment log stores several states in `flags`. Inspection uses bit 2, worth 4 when set. Test that one position with `&`. Comparing the entire number to 4 would fail if another flag were on too.

The starter uses `(void)name;` placeholders to avoid unused-variable warnings. These discard a value without changing it; they can remain while you add the requested code.

Edit `main.c`, use Run to inspect the output, then Submit to check your work.

The print call is supplied, including the cast for `%u`. Its placeholder result is zero.

## Your Task

1. Replace that zero with a comparison that tests `(flags & inspection)` against `0u`. Keep the original flags; Run should show `Inspected: 1`.

Submit checks the final output, not the technique used. Follow the requested C steps even if a hard-coded print would match.
