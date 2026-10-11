---
title: 'Exercise: Count a Label'
slug: exercise-string-length
order: 2
language: c
lesson_type: coding
runtime: server
summary: Use strlen to count characters while leaving room for the terminator.
seo_title: 'Exercise: Count a Label | Learn C Programming'
seo_description: Use strlen to count characters while leaving room for the terminator.
seo_keywords:
- C programming
- 'exercise: count a label'
- learn C
validation_rules:
- type: equals
  target: output
  value: 'Letters: 5'
  message: "Set letters from strlen(label), not sizeof label. Expected output: Letters: 5."
hints:
- Use char label[] = "Trail"; then printf with %zu and strlen(label).
---

# Count the letters on a trail marker

A trail marker needs its label length printed. The starter supplies the terminated array, the headers, and the print statement. Its `letters` value is currently zero. `strlen` counts characters up to, but not including, the `\0` terminator. It returns `size_t`, so use `%zu` in `printf` to display the result.

The label has six array elements but five letters before its terminator. Edit `main.c`, Run, then Submit. Keep the supplied `%zu` conversion.

## Your Task

1. Initialize `letters` with `strlen(label)` instead of 0. The supplied `%zu` print should produce `Letters: 5` followed by a newline.

Submit compares the complete printed output for the supplied data. It does not inspect your algorithm; use the requested technique rather than printing the answer directly.
