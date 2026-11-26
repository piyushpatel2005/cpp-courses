---
title: "What Is a Loop?"
slug: "what-is-a-loop"
order: 1
language: "cpp"
runtime: "pyodide"
lesson_type: "informational"
summary: "Trace repeated work through a starting value, a condition, and a change."
seo_title: "What Is a Loop? | C++ Programming"
seo_description: "Trace repeated work through a starting value, a condition, and a change."
seo_keywords: ["C++", "loops", "what is a loop"]
---

The supplied `for` lines in the decision lessons ran one decision for several values. This section explains how that repetition works. Start with a smaller job: labeling three tables. Separate output statements would work, but a loop lets one statement handle each table number.

A **loop** describes a piece of work once and repeats it. One trip through that work is called an **iteration**. The computer does not guess how many repetitions you intended: your program must provide a rule for continuing and a way to reach the end.

## Three questions before writing code

For the table labels, the plan is:

- **Where do we start?** Set the current table number to 1.
- **When should we continue?** Continue while the table number is at most 3.
- **What changes each time?** Display the current number, then increase it by 1.

The changing number is the loop's **state**. A condition examines that state before each repetition.

| Number before the check | At most 3? | Work performed |
| --- | --- | --- |
| 1 | Yes | Display table 1; change number to 2 |
| 2 | Yes | Display table 2; change number to 3 |
| 3 | Yes | Display table 3; change number to 4 |
| 4 | No | Leave the loop |

Notice the final check. The number reaches 4, but table 4 is not displayed. A checked-before loop can also perform no work at all if its first condition is false.

## Make the stopping point reachable

If the number never changed, the same true condition would be checked again and again. That is an **infinite loop**. Before running a loop, identify the statement that moves its state toward stopping.

A loop is different from an `if`: an `if` chooses whether to run its body once, while a loop can return to its condition and run its body again. Next, you will translate this repeat-and-check plan into C++ syntax.

The diagram uses a shorter count starting at 0 to show where execution goes after each update. Unlike the table-label plan, its condition is `i < 2`.

![Check, Work, Repeat.](what-is-a-loop-example.svg)

Follow the counter through two turns. It starts at 0, prints 0, increases to 1, prints 1, and increases to 2. Execution returns to the check after each update; only the false check takes the exit route. The notation `++i` means “add one to i.”
