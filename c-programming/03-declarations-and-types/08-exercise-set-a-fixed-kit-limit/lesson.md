---
title: 'Exercise: Keep local names and constants clear'
slug: exercise-set-a-fixed-kit-limit
order: 8
language: c
lesson_type: coding
runtime: server
summary: Use const for a fixed C value and understand a name limited to its block.
seo_title: 'Exercise: Keep local names and constants clear | Learn C Programming'
seo_description: Use const for a fixed C value and understand a name limited to its
  block. Follow a neighborhood repair workshop example.
seo_keywords:
- C programming
- C keep local names and constants clear
- beginner C exercises
hints:
- Declare the fixed value outside the inner braces so both prints can access it.
validation_rules:
- type: equals
  target: output
  value: 'Free slots: 5

    Slot limit: 12'
  message: Match the requested output exactly (surrounding whitespace is ignored).
---
# Count free kit slots

A first-aid kit has twelve slots, with seven filled. The starter supplies `const int slot_limit = 12;` and `int filled = 7;`. An inner block also supplies a temporary `free_slots` value and its print call, so the program runs before you finish it.

## Your Task

1. Complete the kit report: calculate `free_slots` from `slot_limit` and `filled` inside the inner block, then print the fixed limit after that block. The two lines must be `Free slots: 5` and `Slot limit: 12`, each ending in a newline.

Work in two stages in `main.c`. First replace the temporary addition used for `free_slots`; its supplied print should show five. Then add the print of `slot_limit` after the inner block. Run after each stage and Submit when both lines are ready.

Keep the first print inside the inner braces, where `free_slots` is in scope. The second uses `slot_limit`, which is available in the surrounding block. Submit checks the complete output together, not separate stages, block structure, or `const`.
