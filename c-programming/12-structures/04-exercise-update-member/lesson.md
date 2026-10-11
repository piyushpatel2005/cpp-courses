---
title: 'Exercise: Update a Record Member'
slug: exercise-update-member
order: 4
language: c
lesson_type: coding
runtime: server
summary: Initialize a struct and update one member with dot notation.
seo_title: 'Exercise: Update a Record Member | Learn C Programming'
seo_description: Initialize a struct and update one member with dot notation.
seo_keywords:
- C programming
- exercise-update-member
- workshop records
validation_rules:
- type: equals
  target: output
  value: 'Poster paper: 6 rolls'
  message: 'Print Poster paper: 6 rolls on stdout (outer whitespace ignored).'
hints:
- Use poster.rolls += 2 before printf.
---

# Exercise: Update a Record Member

The poster-paper record says four rolls, and two more have arrived. Change the stored count before printing the label.

Edit `main.c`, use Run to inspect the output, then Submit to check your work.

The record and print call are supplied. Run first to see the original four rolls.

## Your Task

1. Before `printf`, add two to `poster.rolls` with `+=`. Run again to check `Poster paper: 6 rolls`.

If you still see four rolls, make sure the update happens before `printf`.

Submit checks the final output, not the technique used. Follow the requested C steps even if a hard-coded print would match.
