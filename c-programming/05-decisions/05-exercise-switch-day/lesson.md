---
title: 'Exercise: Choose a Service Desk'
slug: exercise-switch-day
order: 5
language: c
lesson_type: coding
runtime: server
summary: Select a named service desk with switch and a default branch.
seo_title: 'Exercise: Choose a Service Desk | Learn C Programming'
seo_description: Select a named service desk with switch and a default branch.
seo_keywords:
- C programming
- 'exercise: choose a service desk'
- learn C
validation_rules:
- type: equals
  target: output
  value: Repairs
  message: Check your exact output, including capitalization and line order.
hints:
- A case label ends with a colon; put break after each printf.
---
# Match a desk to a service

At the community center, each desk number names a service. The starter supplies `desk = 3` and an empty switch structure. Add the case bodies inside it.

## Your Task

1. Complete `switch (desk)` so desk 1 prints `Information`, desk 2 prints `Bookings`, desk 3 prints `Repairs`, and any other value prints `Unknown desk`. End each message with a newline and prevent fall-through with `break`.

Edit `main.c` and Run with desk numbers 1, 2, 3, and 8. Each run should print one message, never several. Restore 3 before Submit; the expected submitted output is `Repairs`.

The single output check sees only desk 3. It does not award separate checks for cases 1, 2, or the fallback, so those manual runs matter. Keep all the requested cases even after the submitted value passes.
