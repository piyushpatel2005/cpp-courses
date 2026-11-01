---
title: 'Exercise: Print the Opening Sign'
slug: exercise-workshop-sign
order: 6
language: c
lesson_type: coding
runtime: server
summary: Change a complete C starter to print two distinct opening lines.
seo_title: 'Exercise: Print the Opening Sign | Learn C Programming'
seo_description: Change a complete C starter to print two distinct opening lines.
seo_keywords:
- C programming
- exercise workshop sign
- C beginner exercises
hints:
- Put each line in its own printf call and end it with \n.
validation_rules:
- type: equals
  target: output
  value: 'Makers'' repair bench

    Drop-offs welcome'
  message: Check the complete printed output and line order.
---
# Make an entrance sign

The front desk's example printed one line. The entrance needs two. Open `main.c`: the include and `main` are already there. The text between `/*` and `*/` is a **comment** for you to read; C does not execute it.

Add your calls inside `main`, before `return 0;`. The `TODO (Task 1)` comment marks the insertion point for the numbered task; replace that comment with your calls. Later TODOs will say whether to insert code or replace a temporary value. An apostrophe in `Makers'` can go directly inside a double-quoted string.

## Your Task

1. Print the two-line entrance sign with separate `printf` calls: first `Makers' repair bench`, then `Drop-offs welcome`. End each line with a newline.

Build the sign in two small stages. Run after adding the first call and check its line. Then add the welcome call and Run again. Submit checks the complete two-line output together; it does not give separate credit for each stage or inspect which printing function you used.
