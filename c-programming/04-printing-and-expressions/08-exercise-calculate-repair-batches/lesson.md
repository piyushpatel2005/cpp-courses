---
title: 'Exercise: Evaluate expressions before printing'
slug: exercise-calculate-repair-batches
order: 8
language: c
lesson_type: coding
runtime: server
summary: Use C expression precedence and convert before division for a fractional
  result.
seo_title: 'Exercise: Evaluate expressions before printing | Learn C Programming'
seo_description: Use C expression precedence and convert before division for a fractional
  result. Follow a neighborhood repair workshop example.
seo_keywords:
- C programming
- C evaluate expressions before printing
- beginner C exercises
hints:
- Convert `total` before dividing by `trays`; `%.2f` then rounds the display.
validation_rules:
- type: equals
  target: output
  value: 'Reflectors: 8 | Whole: 2 | Average: 2.67'
  message: Match the requested output exactly (surrounding whitespace is ignored).
---
# Divide reflectors among trays

Three trays each hold two reflectors, with two more reflectors waiting. Work out the total and both ways of dividing it among the trays.

The starter provides `trays`, `per_tray`, and `extra`. It also prints `total`, `whole`, and `average`, which use temporary expressions so you can run each stage. Initially they print 7, 7, and 7.00; none is the requested result.

## Your Task

1. Replace the temporary expressions for `total`, `whole`, and `average`: calculate the reflector total from the supplied values, divide it by `trays` as integers, then use conversion before division for the fractional average.

Keep the supplied print call. Work through the calculations in order, pressing Run after each one:

- After fixing `total`, the report should begin `Reflectors: 8`.
- After fixing `whole`, its field should read `Whole: 2`.
- After fixing `average`, its field should read `Average: 2.67`.

The complete line is `Reflectors: 8 | Whole: 2 | Average: 2.67`. Submit checks that whole line together; these Run checkpoints are not independent graded tasks. The check also cannot prove which expressions you used. Check for the cast before division in your source.
