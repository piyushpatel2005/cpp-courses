---
title: 'Exercise: Name a Status with enum'
slug: exercise-enum-status
order: 2
language: c
lesson_type: coding
runtime: server
summary: Use an enum name instead of an unexplained integer status.
seo_title: 'Exercise: Name a Status with enum | Learn C Programming'
seo_description: Use an enum name instead of an unexplained integer status.
seo_keywords:
- C programming
- exercise-enum-status
- workshop records
validation_rules:
- type: equals
  target: output
  value: 'Confirmed: 1'
  message: 'Print Confirmed: 1 on stdout (outer whitespace ignored).'
hints:
- Use the supplied CONFIRMED enumerator as the initial value of state.
---

# Exercise: Name a Status with enum

The applicant is confirmed. Give that status a name so the comparison reads like a check of the application, not a test against an unexplained number.

Edit `main.c`, use Run to inspect the output, then Submit to check your work.

The enum and comparison are supplied; the applicant starts as `WAITING`, so Run prints `Confirmed: 0`.

## Your Task

1. Change the initializer of `state` to `CONFIRMED`. The comparison should now print `Confirmed: 1`.

Keep the supplied comparison with `CONFIRMED`. Printing a literal 1 would hide the decision the code is meant to make.

Submit checks the final output, not the technique used. Follow the requested C steps even if a hard-coded print would match.
