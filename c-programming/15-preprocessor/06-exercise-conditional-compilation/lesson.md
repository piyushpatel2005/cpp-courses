---
title: 'Exercise: Show an Inventory Diagnostic When Enabled'
slug: exercise-conditional-compilation
order: 6
language: c
lesson_type: coding
runtime: server
summary: 'Wrap a debug print in #ifdef without changing the normal output.'
seo_title: 'Exercise: Show an Inventory Diagnostic When Enabled | Learn C Programming'
seo_description: 'Wrap a debug print in #ifdef without changing the normal output.'
seo_keywords:
- C programming
- exercise conditional compilation
- C beginner exercises
validation_rules:
- type: equals
  target: output
  value: 'Debug stock: 6

    Stock: 6'
  message: Check the complete printed output and line order.
hints:
- 'Put the debug printf between #ifdef SHOW_DEBUG and #endif; put the other printf
  below.'
---

# Leave the public label readable

The stock report must always show its count. Its debug line belongs inside the `SHOW_DEBUG` block; the ordinary line belongs after `#endif`. The starter defines `SHOW_DEBUG` for this run.

Edit `main.c`, use Run to inspect the output, then Submit to check your work.

The public print is supplied outside the conditional block.

## Your Task

1. Insert a print of `stock` as `Debug stock: %d\n` inside the `#ifdef SHOW_DEBUG` block. With the supplied definition, Run should show `Debug stock: 6`, then `Stock: 6`.

To check the condition, temporarily remove the `#define SHOW_DEBUG` line. Only `Stock: 6` should remain. Restore the definition before Submit.

Submit checks the final output, not the technique used. Follow the requested C steps even if a hard-coded print would match.
