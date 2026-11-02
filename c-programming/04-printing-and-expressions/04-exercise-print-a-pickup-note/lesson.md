---
title: 'Exercise: Build lines with escapes and multiple calls'
slug: exercise-print-a-pickup-note
order: 4
language: c
lesson_type: coding
runtime: server
summary: Use multiple C printf calls to print a repair note and a folder path.
seo_title: 'Exercise: Build lines with escapes and multiple calls | Learn C Programming'
seo_description: Print a repair note with quotation marks, a sample folder path, and two newlines.
seo_keywords: [C programming, C printf escape sequences, beginner C exercises]
hints:
  - 'The first call can end at `Clock: `; the next finishes the line with `\n`.'
validation_rules:
  - type: equals
    target: output
    value: |-
      Clock: "ready"
      Folder: C:\pickup
    message: Match the two requested lines exactly (surrounding whitespace is ignored).
---
# Print a clock pickup note

The workshop has finished repairing a clock. Print its status and a sample folder path where its pickup note could be kept. As in the radio example, use separate `printf` calls and escape the quotation marks and backslash inside the C strings. The path is printed text; this program does not save a file.

## Your Task

1. Print `Clock: "ready"` on the first line and `Folder: C:\pickup` on the second, using at least two `printf` calls. End both lines with `\n`.

Edit `main.c` and press Run after writing the first line. Add the folder path, Run again, then Submit. Submit checks the complete output, not the number of calls, so keep the requested separate calls even though a single call could produce the same text.
