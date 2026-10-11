---
title: Compiled and interpreted programs
slug: compiled-and-interpreted
order: 4
language: c
lesson_type: informational
runtime: server
summary: Compare a compiled C workflow with execution through an interpreter without
  oversimplifying either.
seo_title: Compiled and interpreted programs | Learn C Programming
seo_description: Compare a compiled C workflow with execution through an interpreter
  without oversimplifying either.
seo_keywords:
- programming fundamentals
- C beginners
- compiled and interpreted
---
# Two common ways to run a program

The last lesson used a build followed by a separate run. That is the usual C workflow:

```text
main.c → compiler and linker → executable → run → output
```

Another program, called an **interpreter**, can carry out a program's instructions without asking you to build a separate executable first. A common Python workflow looks like this:

```text
sign.py → Python interpreter → output
```

You do not need to learn Python here. The comparison is about the steps between source and output, not which language is better.

These workflows can overlap. An interpreter may translate source into intermediate instructions before executing them; an implementation can combine compilation and interpretation. Calling C a compiled language describes its usual tools, not a rule that no other implementation is possible.

For our C programs, remember the practical consequence: an edit changes the source file. It does not change an executable you built earlier. Rebuild before checking the new sign's wording.
