---
title: "Exercise: Choose a Ticket Message"
slug: exercise-ticket-check
order: 3
language: c
lesson_type: coding
runtime: server
summary: "Use if/else and a comparison to print a message for a fixed age."
seo_title: "Exercise: Choose a Ticket Message | Learn C Programming"
seo_description: "Use if/else and a comparison to print a message for a fixed age."
seo_keywords: ["C programming", "C exercise ticket check", "learn C for beginners"]
validation_rules:
  - type: equals
    target: output
    value: "Standard ticket"
    message: "Print exactly 'Standard ticket' (ignoring surrounding whitespace)."
hints:
  - "The comparison is age >= 12. Put one printf in each branch."
---
# Choose the ticket message

At the event booth, age 12 is the first age for a standard ticket. The starter supplies `age = 14` and an unfinished `if`/`else`. Its temporary `age == 0` condition is not the ticket rule; replace it. Both branches are safe to run but neither prints a message yet.

## Your Task

1. Complete the `if`/`else` so ages at least 12 print `Standard ticket` and younger ages print `Junior ticket`. End the selected message with a newline.

Edit `main.c`, Run, then Submit with `age` restored to 14. That submitted run should print just `Standard ticket`.

## Check the boundary yourself

| Temporary age | Expected message |
| --- | --- |
| 11 | Junior ticket |
| 12 | Standard ticket |
| 14 | Standard ticket |

Use `>=`, not `>`, to include 12. Do not put either message after the entire conditional, where it would print for every age.

The automatic check sees only the age-14 output. It cannot independently check the junior branch or prove you used a conditional. Run the other two values in the table before restoring 14; passing Submit alone does not check every path.
