---
title: "Exercise: Print percent signs and aligned values"
slug: "exercise-align-a-cleaning-report"
order: 6
language: "c"
lesson_type: "coding"
runtime: "server"
summary: "Use %% for a literal percent sign and printf width and precision for aligned C output."
seo_title: "Exercise: Print percent signs and aligned values | Learn C Programming"
seo_description: "Use %% for a literal percent sign and printf width and precision for aligned C output. Follow a neighborhood repair workshop example."
seo_keywords: ["C programming", "C print percent signs and aligned values", "beginner C exercises"]
validation_rules:
  - type: equals
    target: "output"
    value: "Clean:   7 | Soap: 1.25 L | Target: 70%"
    message: "Match the requested output exactly (surrounding whitespace is ignored)."
hints: ["A one-digit value in `%3d` gets two leading spaces; `%%` uses no extra argument."]
---
# Line up a cleaning report

The cleaning team has cleaned seven items using 1.25 liters of soap. Its target is 70%. Give the count the same three-character field used in the repair report.

## Your Task

1. Using `int cleaned = 7;` and `double liters = 1.25;`, print `Clean:   7 | Soap: 1.25 L | Target: 70%` and a newline. Format the values with `%3d`, `%.2f`, and `%%`.

Write your code inside `main` in `main.c`, then Run and Submit. Between the colon in `Clean:` and 7, there must be three spaces: one from `Clean: ` and two from the `%3d` field.

The check preserves spaces inside the line. It cannot tell whether you used formatting or typed the final values directly, so inspect the format string as well.
