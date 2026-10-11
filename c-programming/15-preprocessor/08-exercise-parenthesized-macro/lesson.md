---
title: 'Exercise: Keep a Macro Calculation Grouped'
slug: exercise-parenthesized-macro
order: 8
language: c
lesson_type: coding
runtime: server
summary: Define a small parenthesized macro and test it with a sum argument.
seo_title: 'Exercise: Keep a Macro Calculation Grouped | Learn C Programming'
seo_description: Define a small parenthesized macro and test it with a sum argument.
seo_keywords:
- C programming
- exercise parenthesized macro
- C beginner exercises
validation_rules:
- type: equals
  target: output
  value: 'Parts: 15'
  message: Check the complete printed output and line order.
hints:
- 'Use #define TRIPLE(x) ((x) * 3).'
---

# Request three groups of parts

The previous example doubled a sum. This time the request calls for three groups of `2 + 3` parts. Parentheses must keep the sum together before multiplication; the argument has no side effects.

Edit `main.c`, use Run to inspect the output, then Submit to check your work.

The starter macro expands to its argument unchanged, so it prints `Parts: 5`.

## Your Task

1. Replace the body of `TRIPLE(x)` with a multiplication by 3. Parenthesize both `x` and the whole result. Keep the supplied call; Run should now show `Parts: 15`.

Submit checks the final output, not the technique used. Follow the requested C steps even if a hard-coded print would match.
