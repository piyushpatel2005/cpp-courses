---
title: 'Exercise: Declare and Convert'
slug: exercise-prototype
order: 5
language: c
lesson_type: coding
runtime: server
summary: Declare a function before calling its supplied definition below main.
seo_title: 'Exercise: Declare and Convert | Learn C Programming'
seo_description: Declare a function before calling its supplied definition below main.
seo_keywords:
- C programming
- 'exercise: declare and convert'
- learn C
validation_rules:
- type: equals
  target: output
  value: 'Items: 24'
  message: "Declare items_in_boxes before its call, with the same int return and two int parameter types as the supplied definition. Expected output: Items: 24."
hints:
- The prototype has a semicolon and no body; the definition has the same types and a return statement.
---

# Count the items in the boxes

A stock list counts boxes, but the display needs individual items. Declare the conversion function above `main` so the compiler can check the call. Its definition is already supplied below `main`. The print temporarily uses 0 instead of calling it, so the starter can run before you have added the prototype. The first Run prints `Items: 0`.

Edit `main.c`, add the declaration, and enable the call described below. Then Run and Submit. A prototype contains no body; keep its final semicolon.

## Your Task

1. Enable the conversion call: add `int items_in_boxes(int boxes, int per_box);` before `main`, then replace the print’s placeholder 0 with `items_in_boxes(4, 6)`. Keep the definition below `main`; the program should print `Items: 24` and a newline.
