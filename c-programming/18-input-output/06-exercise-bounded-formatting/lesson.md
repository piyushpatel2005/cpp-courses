---
title: "Exercise: Format into a Bounded Buffer"
slug: exercise-bounded-formatting
order: 6
language: c
lesson_type: coding
runtime: server
summary: "Use snprintf, check truncation, then print the finished label."
seo_title: "Exercise: Format into a Bounded Buffer | Learn C Programming"
seo_description: "Use snprintf, check truncation, then print the finished label."
seo_keywords: ["C programming", "exercise-bounded-formatting", "workshop records"]
validation_rules:
  - type: equals
    target: output
    value: "Shelf #3"
    message: "Print Shelf #3 on stdout (outer whitespace ignored)."
hints:
  - "Check written < 0 or (size_t)written >= sizeof label before puts."
---

# Prepare the shelf label

The starter has room for 32 characters including the terminator, and supplies the error/truncation guard and final `puts`. Replace only the placeholder assignment; the guard must stay before the print.

Before your edit, `written` is -1, so the guard returns status 1 without printing the uninitialized array. The course runner may show an exit-status message for this unfinished state. After a successful formatting call, the same guard lets the completed label through.

Edit `main.c`, then use **Run** to inspect the result and **Submit** to compare it with the expected output.

## Your Task

1. Replace `-1` in the initialization of `written` with a call to `snprintf(label, sizeof label, ...)` that formats `"Shelf"` and `3` using `"%s #%d"`. The supplied print should show `Shelf #3`.

The check compares the complete output, ignoring whitespace at the beginning and end. It does not inspect your source or prove memory safety. Follow the requested function calls and review the code as well as the result.
