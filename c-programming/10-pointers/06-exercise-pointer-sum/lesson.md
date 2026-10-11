---
title: 'Exercise: Total with an In-Bounds Pointer'
slug: exercise-pointer-sum
order: 6
language: c
lesson_type: coding
runtime: server
summary: Advance a pointer through a fixed local array while tracking its known length.
seo_title: 'Exercise: Total with an In-Bounds Pointer | Learn C Programming'
seo_description: Advance a pointer through a fixed local array while tracking its known length.
seo_keywords:
- C programming
- exercise pointer sum
- C beginner exercises
validation_rules:
- type: equals
  target: output
  value: 'Capacity: 18'
  message: "Make exactly four in-bounds reads, adding each pointed-to value before advancing. Expected output: Capacity: 18."
hints:
- Start int *cursor = packs; add *cursor, then increment cursor after each valid access.
---

# Total the battery packs

Four battery packs need one capacity total. Start your pointer at the first element, read it, and advance to the next. On the last pass, advancing produces a one-past-end pointer, which is allowed, but never dereference it. The loop needs exactly four reads.

Edit `main.c` before the supplied print. Run to inspect the total, then Submit. Never add an extra read merely to see what lies after the array.

## Your Task

1. Accumulate the four elements of `packs` into `total` by reading through an initialized pointer and advancing it after each read. The supplied print should produce `Capacity: 18` and a newline.
