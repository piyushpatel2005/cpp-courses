---
title: 'Exercise: Record One Ticket Value'
slug: exercise-union-option
order: 2
language: c
lesson_type: coding
runtime: server
summary: Update a union member and read only the member most recently stored.
seo_title: 'Exercise: Record One Ticket Value | Learn C Programming'
seo_description: Update a union member and read only the member most recently stored.
seo_keywords:
- C programming
- exercise union option
- C beginner exercises
validation_rules:
- type: equals
  target: output
  value: 'Priority: B'
  message: Check the complete printed output and line order.
hints:
- Assign the character B to ticket.priority before printf.
---
# Record the ticket's priority

A repair ticket can carry a bay number or a priority letter. This batch needs the letter. The supplied union lists both choices, but this ticket uses only `priority`. Change that member and read it back.

Edit `main.c`, use Run to inspect the output, then Submit to check your work.

The union type and a print of its `priority` member are supplied. The starting priority is `'?'`.

## Your Task

1. Set `ticket.priority` to `'B'` before the print. Run to check `Priority: B`. Do not store a bay number afterward: it would replace the value you intend to read.

Submit checks the final output, not the technique used. Follow the requested C steps even if a hard-coded print would match.
