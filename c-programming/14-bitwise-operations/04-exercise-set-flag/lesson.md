---
title: 'Exercise: Mark a Kit Ready'
slug: exercise-set-flag
order: 4
language: c
lesson_type: coding
runtime: server
summary: Set one flag using OR without removing existing flags.
seo_title: 'Exercise: Mark a Kit Ready | Learn C Programming'
seo_description: Set one flag using OR without removing existing flags.
seo_keywords:
- C programming
- exercise set flag
- C beginner exercises
validation_rules:
- type: equals
  target: output
  value: 'Flags: 9'
  message: Check the complete printed output and line order.
hints:
- 'OR preserves any bits that were already on: flags |= ready.'
---
# Set a kit's ready flag

A kit already has its lowest flag on. The ready bit is worth 8. Combine it with the existing flags using OR rather than replacing the whole value. The printed number will let you check that both bits remain set.

The starter uses `(void)name;` placeholders to avoid unused-variable warnings. These discard a value without changing it; they can remain while you add the requested code.

Edit `main.c`, use Run to inspect the output, then Submit to check your work.

The print call is supplied and initially shows `Flags: 1`.

## Your Task

1. Before the print, set the `ready` bit in `flags` using `|` or `|=`. Run to check `Flags: 9`. Calculate from the mask rather than assigning a literal 9.

Submit checks the final output, not the technique used. Follow the requested C steps even if a hard-coded print would match.
