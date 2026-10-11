---
title: "Exercise: Declare and initialize variables"
slug: "exercise-label-a-repair-bin"
order: 2
language: "c"
lesson_type: "coding"
runtime: "server"
summary: "Declare and initialize C int variables before using them."
seo_title: "Exercise: Declare and initialize variables | Learn C Programming"
seo_description: "Declare and initialize C int variables before using them. Follow a neighborhood repair workshop example."
seo_keywords: ["C programming", "C declare and initialize variables", "beginner C exercises"]
validation_rules:
  - type: equals
    target: "output"
    value: "Bin: 12 screws, 8 washers"
    message: "Match the requested output exactly (surrounding whitespace is ignored)."
hints: ["Start with `int screws = 12;` and pass the variables to printf in label order."]
---
# Label the parts bin

The glue has a label, but the screws and washers beside it do not. Keep a separate count for each kind of part, then put both into one label.

Work inside `main` in `main.c`. Keep the include and the return statement; replace the comment with your declarations and print call.

## Your Task

1. Make a bin label from `int screws = 12;` and `int washers = 8;`. Print their values as `Bin: 12 screws, 8 washers`, followed by a newline.

Run the program before submitting. The first `%d` should read `screws`; the second should read `washers`. If the numbers are reversed, check the argument order rather than changing the counts.

This check sees the final label. Read your source too: the counts should come from the two named variables, not numbers embedded in the string.
