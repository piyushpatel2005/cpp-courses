---
title: 'Exercise: Read a Tagged Repair Ticket'
slug: exercise-tagged-ticket
order: 4
language: c
lesson_type: coding
runtime: server
summary: Select the active union member from an enum tag.
seo_title: 'Exercise: Read a Tagged Repair Ticket | Learn C Programming'
seo_description: Select the active union member from an enum tag.
seo_keywords:
- C programming
- exercise tagged ticket
- C beginner exercises
validation_rules:
- type: equals
  target: output
  value: 'Grade: C'
  message: Check the complete printed output and line order.
hints:
- Match GRADE with value.grade and PARTS with value.count.
---
# Print the value on a tagged ticket

This ticket stores a grade rather than a parts count. Check its `kind` before choosing which union member to print. Reading `value.count` when `value.grade` was stored would not give you the ticket's grade.

Edit `main.c`, use Run to inspect the output, then Submit to check your work.

The parts branch is supplied, and the grade branch is empty. The condition keeps the program from reading the wrong member while you work.

## Your Task

1. In the `GRADE` branch, print `ticket.value.grade` with `%c` so the supplied ticket produces `Grade: C` followed by a newline.

To test the supplied parts branch, temporarily use `{.kind = PARTS, .value.count = 8}` as the initializer. Run should show `Parts: 8`. Restore the grade initializer before Submit.

Submit checks the final output, not the technique used. Follow the requested C steps even if a hard-coded print would match.
