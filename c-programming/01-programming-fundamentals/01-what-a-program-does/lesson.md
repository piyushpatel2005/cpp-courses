---
title: What a program actually does
slug: what-a-program-does
order: 1
language: c
lesson_type: informational
runtime: server
summary: Follow instructions, input, storage, and output through a tiny workshop task.
seo_title: What a program actually does | Learn C Programming
seo_description: Follow instructions, input, storage, and output through a tiny workshop
  task.
seo_keywords:
- programming fundamentals
- C beginners
- what a program does
---
# What is a program?

At a high level, program is set of instructions to follow sequentially. Let's go step by step and understand this concept with an analogy.

At the neighborhood repair workshop, someone keeps track of donated tools. The way they keep track of donated tool is also an algorithm. On paper, the instructions might look something like this.

1. start the tally of donated tools at zero
2. Whenever someone donates a tool, add each donation to the total
3. Finally, when someone asks for total tools available, show the total. 

A program gives the computer those instructions in enough detail to follow them. If you skip the starting count and do not explicitly say to start the tally of tools at zero, it may produce incorrect result or it may not know how to calculate.

## Sequence Matters

Let's suppose you're asked to keep track of **daily** donated tools. That means you're supposed to calculate how many tools were donated yesterday, today, etc. Suppose two people visited today and brought 2 and 3 tools respectively. These two numbers are your inputs which you have to add to your daily total count and when someone asks you display total as 5. However, if you forgot to reset the total to zero at the beginning of the day, the total might contain yesterday's value and you add 2 + 3 in that total. This might produce incorrect results for today's donation. So, the order of operations matter.

Your order of operations might look like this for keeping track of tools over days.

1. At the beginning of the day, set the total count at zero.
2. For every donation of tools, add the number of tools to the total.
3. When someone asks for total, display the total.
4. On the next day, start with step 1.

<!-- TODO: Add diagram explaining above steps in loop -->

When you're learning programming for the first time, it's always a good idea to write the sequence of steps on paper. 

