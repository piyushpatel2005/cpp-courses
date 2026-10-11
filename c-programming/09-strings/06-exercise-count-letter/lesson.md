---
title: 'Exercise: Count a Letter in a Label'
slug: exercise-count-letter
order: 6
language: c
lesson_type: coding
runtime: server
summary: Loop through a C string and count matching characters.
seo_title: 'Exercise: Count a Letter in a Label | Learn C Programming'
seo_description: Loop through a C string and count matching characters.
seo_keywords:
- C programming
- exercise count letter
- C beginner exercises
validation_rules:
- type: equals
  target: output
  value: 'Letters a: 3'
  message: "Start count at zero, visit letters until the null terminator, and increment only for lowercase a. Expected output: Letters a: 3."
hints:
- Stop the loop when label[i] == '\0'; increment count for the character 'a'.
---

# Count the letter stencils

Count each lowercase `a` in the supplied sign label. Move through the string until `\0`, adding one only when the current character is `'a'`. An uppercase `A` should not contribute to this count.

The print is already supplied. In `banana`, the matches occur at indexes 1, 3, and 5. Edit `main.c`, Run, then Submit. As a manual check, `"BANANA"` should give zero; restore `"banana"` afterward.

## Your Task

1. Count lowercase `a` characters in `label`, stopping at its null terminator. Update `count` only for a match; the supplied print should produce `Letters a: 3` and a newline.
