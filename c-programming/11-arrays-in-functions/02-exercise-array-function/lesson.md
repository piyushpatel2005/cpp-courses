---
title: 'Exercise: Total Readings in a Function'
slug: exercise-array-function
order: 2
language: c
lesson_type: coding
runtime: server
summary: Use an array parameter and separate count to sum an entire caller-owned array.
seo_title: 'Exercise: Total Readings in a Function | Learn C Programming'
seo_description: Use an array parameter and separate count to sum an entire caller-owned array.
seo_keywords:
- C programming
- exercise array function
- C beginner exercises
validation_rules:
- type: equals
  target: output
  value: 'Boxes: 13'
  message: "Start a local total at zero, add boxes[i] for i < count, and return total. Expected output: Boxes: 13."
hints:
- Use a size_t index less than count and return the accumulator.
---

# Total donated boxes

`main` already supplies the donated box counts and their length. Your function needs only to add elements at indexes below `count` and return the total. Keep the existing print in `main`; the function should calculate, not print.

The starter returns zero, so Run begins with `Boxes: 0`. Edit the helper in `main.c`, Run, then Submit. A count of zero should return zero without accessing an element.

## Your Task

1. Complete the supplied `sum_boxes` body rather than returning the placeholder 0. Loop over exactly `count` elements and return their sum. Keep the supplied call and print exactly `Boxes: 13` with a newline.

As a manual check, replace one box count and see whether the result changes; then restore it.

Submit compares the complete printed output for the supplied data. It does not inspect your algorithm; use the requested technique rather than printing the answer directly.
