---
title: "Exercise: Print a Formatted Label"
slug: exercise-formatted-stdout
order: 2
language: c
lesson_type: coding
runtime: server
summary: "Use printf to send formatted values to stdout."
seo_title: "Exercise: Print a Formatted Label | Learn C Programming"
seo_description: "Use printf to send formatted values to stdout."
seo_keywords: ["C programming", "exercise-formatted-stdout", "workshop records"]
validation_rules:
  - type: equals
    target: output
    value: "Carving: 5 places"
    message: "Print Carving: 5 places on stdout (outer whitespace ignored)."
hints:
  - "Match format placeholders to activity and places in that order."
---

# Print the carving sign

Five places remain in the carving session. `activity` and `places` already hold the data. Write a format string that describes the sign, then pass the values in placeholder order.

Edit `main.c`, then use **Run** to inspect the result and **Submit** to compare it with the expected output.

## Your Task

1. Use one `printf` call with `%s` and `%d` and the supplied variables to print `Carving: 5 places` followed by a newline.

The check compares the complete output, ignoring whitespace at the beginning and end. It does not inspect your source or prove memory safety. Follow the requested function calls and review the code as well as the result.
