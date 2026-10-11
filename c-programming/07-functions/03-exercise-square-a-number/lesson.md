---
title: "Exercise: Return a Square"
slug: exercise-square-a-number
order: 3
language: c
lesson_type: coding
runtime: server
summary: "Define an int function that returns the square of its parameter."
seo_title: "Exercise: Return a Square | Learn C Programming"
seo_description: "Define an int function that returns the square of its parameter."
seo_keywords: ["C programming", "C exercise square a number", "learn C for beginners"]
validation_rules:
  - type: equals
    target: output
    value: "Area: 25"
    message: "Check that square returns side * side, then leave the supplied print and argument 5 unchanged. Expected output: Area: 25."
hints:
  - "The return type is int, so return side * side; rather than printing inside the function."
---

# Calculate a tile’s area

A square tile with side 5 has an area the caller wants to print. The starter already calls `square(5)` from `main` and prints the result. The supplied `square` currently returns the side unchanged, so Run prints `Area: 5`. Replace that placeholder calculation; leave printing to `main`.

The call receives an integer result, not printed text. Edit `main.c`, Run to see that result, then Submit.

## Your Task

1. Change the return expression in `square` to multiply `side` by itself. The supplied call and print should then produce `Area: 25` and a newline.

## Try a second side length

The output check covers only `square(5)`. Try an argument of 3 and look for `Area: 9`, then restore 5. A hard-coded return of 25 would pass the submitted case but fail this one. Keep the multiplication in `square` and the print call in `main`.
