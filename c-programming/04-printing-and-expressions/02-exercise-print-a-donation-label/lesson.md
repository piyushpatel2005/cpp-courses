---
title: "Exercise: Match printf placeholders and arguments"
slug: "exercise-print-a-donation-label"
order: 2
language: "c"
lesson_type: "coding"
runtime: "server"
summary: "Match C printf format conversions to ordered argument types."
seo_title: "Exercise: Match printf placeholders and arguments | Learn C Programming"
seo_description: "Match C printf format conversions to ordered argument types. Follow a neighborhood repair workshop example."
seo_keywords: ["C programming", "C match printf placeholders and arguments", "beginner C exercises"]
validation_rules:
  - type: equals
    target: "output"
    value: "Table E: 3 radios in 2.5 hours"
    message: "Match the requested output exactly (surrounding whitespace is ignored)."
hints: ["Place `table`, `radios`, and `tested_hours` after the format string in that order."]
---
# Print a radio test slip

Three donated radios at table E took 2.5 hours to test. Put those values into one sentence, just as the fan example did for its bench.

## Your Task

1. Declare `char table = 'E';`, `int radios = 3;`, and `double tested_hours = 2.5;`. Use their values in one `printf` call to print `Table E: 3 radios in 2.5 hours`, then a newline.

Write the code inside `main` in `main.c`. Run to inspect the slip, then Submit. Pair `%c`, `%d`, and `%.1f` with `table`, `radios`, and `tested_hours` in that order.

The check compares the printed slip. It does not count your calls or inspect the declarations, so make sure your source follows the requested pattern as well.
