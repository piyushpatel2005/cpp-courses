---
title: "Exercise: Print Characters with putchar"
slug: exercise-character-output
order: 4
language: c
lesson_type: coding
runtime: server
summary: "Write individual characters to stdout with putchar."
seo_title: "Exercise: Print Characters with putchar | Learn C Programming"
seo_description: "Write individual characters to stdout with putchar."
seo_keywords: ["C programming", "exercise-character-output", "workshop records"]
validation_rules:
  - type: equals
    target: output
    value: "GO"
    message: "Print GO on stdout (outer whitespace ignored)."
hints:
  - "Put a single quoted character into each call."
---

# Build a two-letter mark

The collection basket needs a short `GO` mark. Use character literals such as `'G'`, not strings such as `"G"`, because `putchar` writes a single character.

Edit `main.c`, then use **Run** to inspect the result and **Submit** to compare it with the expected output.

## Your Task

1. Call `putchar` three times: once for `'G'`, once for `'O'`, and once for `'\n'`. The output should be one line, `GO`.

The check compares the complete output, ignoring whitespace at the beginning and end. It does not inspect your source or prove memory safety. Follow the requested function calls and review the code as well as the result.
