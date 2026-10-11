---
title: "Exercise: Assign a new value"
slug: "exercise-update-tool-checkout"
order: 4
language: "c"
lesson_type: "coding"
runtime: "server"
summary: "Distinguish C variable initialization from later assignment."
seo_title: "Exercise: Assign a new value | Learn C Programming"
seo_description: "Distinguish C variable initialization from later assignment. Follow a neighborhood repair workshop example."
seo_keywords: ["C programming", "C assign a new value", "beginner C exercises"]
validation_rules:
  - type: equals
    target: "output"
    value: "Clamps out: 6"
    message: "Match the requested output exactly (surrounding whitespace is ignored)."
hints: ["Assignment reads `clamps_out` on the right before replacing it on the left."]
---
# Update the checkout board

Nine clamps are borrowed, and three have just been returned. The starter already initializes `clamps_out` and prints it. Before you edit anything, Run shows `Clamps out: 9`.

## Your Task

1. Before the supplied print call, assign a new value to `clamps_out` by subtracting 3 from its current value.

Run again: the board should now say `Clamps out: 6`. Submit after checking that line. Use the existing variable on both sides of the assignment; do not redeclare it or change the original borrowed count.

If nine still prints, check that the assignment comes before `printf`. The output check cannot tell an update from a hard-coded answer, so check that your right-hand expression reads `clamps_out`.
