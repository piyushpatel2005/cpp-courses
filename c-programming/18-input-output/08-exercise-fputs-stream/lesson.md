---
title: "Exercise: Write a Line to stdout with fputs"
slug: exercise-fputs-stream
order: 8
language: c
lesson_type: coding
runtime: server
summary: "Use fputs with stdout and an explicit newline."
seo_title: "Exercise: Write a Line to stdout with fputs | Learn C Programming"
seo_description: "Use fputs with stdout and an explicit newline."
seo_keywords: ["C programming", "exercise-fputs-stream", "workshop records"]
validation_rules:
  - type: equals
    target: output
    value: "Welcome desk ready"
    message: "Print Welcome desk ready on stdout (outer whitespace ignored)."
hints:
  - "Supply stdout as the second argument; include newline in the string."
---

# Post the ready notice

The welcome desk has a complete message; there are no values to substitute. `fputs` can send that string directly to `stdout`. Unlike `puts`, it does not add a newline.

Edit `main.c`, then use **Run** to inspect the result and **Submit** to compare it with the expected output.

## Your Task

1. Use `fputs` to send `Welcome desk ready` followed by `\n` to `stdout`.

The check compares the complete output, ignoring whitespace at the beginning and end. It does not inspect your source or prove memory safety. Follow the requested function calls and review the code as well as the result.
