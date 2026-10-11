---
title: 'Exercise: Build lines with escapes and multiple calls'
slug: exercise-print-a-pickup-note
order: 4
language: c
lesson_type: coding
runtime: server
summary: Use multiple C printf calls and newline, quote, and backslash escapes.
seo_title: 'Exercise: Build lines with escapes and multiple calls | Learn C Programming'
seo_description: Use multiple C printf calls and newline, quote, and backslash escapes.
  Follow a neighborhood repair workshop example.
seo_keywords:
- C programming
- C build lines with escapes and multiple calls
- beginner C exercises
hints:
- 'The first call can end at `Clock: `; the next finishes the line with `\n`.'
validation_rules:
- type: equals
  target: output
  value: 'Clock: "ready"

    Desk \ pickup'
  message: Match the requested output exactly (surrounding whitespace is ignored).
---
# Write a clock pickup note

The clock is ready at the pickup desk. Use separate `printf` calls for its two output lines. You may build the first line from more than one call, as the lantern example did.

## Your Task

1. Print the two-line note with at least two `printf` calls: `Clock: "ready"` on the first line and `Desk \ pickup` on the second. End both lines with newlines, and use string escapes for the quotes and backslash.

Build one line at a time in `main.c`. First Run to check the quotes around `ready`. Then add the route and Run again to check that it contains exactly one visible backslash. Submit compares the complete note together, not the two stages independently or the number of calls.
