---
title: 'Exercise: Make a Countdown'
slug: exercise-countdown
order: 4
language: c
lesson_type: coding
runtime: server
summary: Use a while loop to produce a countdown and stop at zero.
seo_title: 'Exercise: Make a Countdown | Learn C Programming'
seo_description: Use a while loop to produce a countdown and stop at zero.
seo_keywords:
- C programming
- C exercise countdown
- learn C for beginners
hints:
- Use while (remaining > 0), print remaining, decrement it, then print Start! after
  the loop.
validation_rules:
- type: equals
  target: output
  value: '4

    3

    2

    1

    Start!'
  message: Print exactly '4\n3\n2\n1\nStart!' (ignoring surrounding whitespace).
---
# Count down to Start

The launch sign should count down from four and then show one `Start!` message. The starter includes a working loop structure and its update, but no output. The update uses `remaining = remaining - 1;` so the unfinished loop still stops.

## Your Task

1. Complete the countdown: print `remaining` and a newline inside the supplied loop before its update, then print `Start!` and a newline once after the loop.

Make the two changes in order in `main.c`. Run after adding the number print; you should see 4, 3, 2, 1 with no zero. Then add the final message and Run again. Submit checks the entire five-line output together, not the two stages independently.

At the last pass, 1 prints and the update stores 0. The next condition check fails, so the program reaches the final message. Printing after the update would start at 3 and end at 0; printing `Start!` inside the loop would repeat it four times.

The check sees output rather than source. Preserve the supplied loop instead of replacing it with fixed print calls.
