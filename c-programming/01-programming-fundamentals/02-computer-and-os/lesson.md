---
title: The computer and the operating system
slug: computer-and-os
order: 2
language: c
lesson_type: informational
runtime: server
summary: Distinguish instructions, memory, input/output, and the operating system.
seo_title: The computer and the operating system | Learn C Programming
seo_description: Distinguish instructions, memory, input/output, and the operating
  system.
seo_keywords:
- programming fundamentals
- C beginners
- computer and memory
---
# Where a program lives while it runs

The donation count has to live somewhere while the program updates it. It helps to separate the computer's working memory from the files it keeps on storage.

![A program moves from storage into working memory; the processor follows its instructions and the operating system manages resources.](program-in-memory-and-os.svg)

- **Storage**, such as a drive, holds saved files, including programs.
- **Memory**, often called RAM, holds instructions and working values while a program runs.
- The **processor**, or CPU, carries out instructions such as adding two counts or comparing them.

The **operating system** is the software that starts programs and manages shared resources. It arranges access to memory, files, and devices. A terminal is a text window where a program can display output; you do not need to know how the screen hardware works to print a message.

When a program finishes, its working values are not automatically saved. If the workshop's total exists only in memory, running the program again does not recover that total. Saving to a file is a separate action; printing the total alone does not save it for the next run.

In the next lesson, we'll distinguish the C text you write from the executable file that the computer can run.
