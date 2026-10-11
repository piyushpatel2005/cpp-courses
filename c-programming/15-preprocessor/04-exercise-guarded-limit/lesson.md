---
title: 'Exercise: Guard a Macro Default'
slug: exercise-guarded-limit
order: 4
language: c
lesson_type: coding
runtime: server
summary: Contrast a guarded macro constant with a typed const object.
seo_title: 'Exercise: Guard a Macro Default | Learn C Programming'
seo_description: Contrast a guarded macro constant with a typed const object.
seo_keywords:
- C programming
- exercise-guarded-limit
- workshop records
validation_rules:
- type: equals
  target: output
  value: 'Open slots: 2'
  message: 'Print Open slots: 2 on stdout (outer whitespace ignored).'
hints:
- 'Put #ifndef, #define, #endif before main.'
---

# Exercise: Guard a Macro Default

There are six badge slots, four of them occupied. Supply a fallback limit that will leave an existing `BADGE_LIMIT` alone.

Edit `main.c`, use Run to inspect the output, then Submit to check your work.

The starter supplies a guarded default of 4, the occupied count, and the print call. It initially shows no open slots.

## Your Task

1. Change only the guarded fallback value of `BADGE_LIMIT` to 6. Leave `#ifndef` and `#endif` around the definition so an existing macro is respected. Run to check `Open slots: 2`.

Keep the directives above `main`; `occupied` remains a typed local `const int`.

Submit checks the final output, not the technique used. Follow the requested C steps even if a hard-coded print would match.
