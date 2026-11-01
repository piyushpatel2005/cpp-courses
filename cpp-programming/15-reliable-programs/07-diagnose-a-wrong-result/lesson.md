---
title: "Diagnose a Wrong Result"
slug: "diagnose-a-wrong-result"
order: 7
language: "cpp"
runtime: "pyodide"
lesson_type: "coding"
summary: "Use small contrasting inputs to locate a logic error without rewriting unrelated code."
seo_title: "Diagnose a Wrong Result | C++ Programming"
seo_description: "Use small contrasting inputs to locate a logic error without rewriting unrelated code."
seo_keywords: ["C++14", "Reliable Small Programs", "diagnose a wrong result"]
---

A program that compiles can still answer the wrong question. Debugging begins with a precise expectation, then a small observation that separates competing explanations. Changing several unrelated lines at once makes that evidence harder to interpret.

The editor totals positive donations. Zero means no donation and a negative entry represents a correction that this particular report must skip. The starter compiles and stays within safe integer bounds, but its condition includes the wrong entries.

## Trace one value at a time

For a separate sample `{4, -2, 0, 7}`, start the total at zero and follow the rule “add only positives.” After `4`, the total is `4`. The next two entries leave it there; `7` contributes at the end. Compare which entries you selected with the condition in the starter's loop. A condition can be syntactically valid yet describe exactly the opposite group.

Use three kinds of sample: mixed values, no qualifying values, and an empty collection. The first reveals which values are selected. The others check that the initial total and unchanged path make sense. You do not need a large dataset to expose this mistake.

The Console already provides all three probes. Repair the selection condition, not the printed answers or the supplied vectors. Keep the accumulation and return in place: they already express the intended reduction once the correct entries reach them.

This is a small debugging cycle you can reuse: state the rule, predict a tiny case, Run, change one cause, then rerun the contrasting cases. Passing one happy-path example is weaker evidence than preserving behavior at the boundaries as well. At the end, remove temporary trace output so the program's report remains clear.

## Your Tasks

Edit **main.cpp**; the supplied Console probes already call your code.

1. Repair the loop condition so only positive entries contribute. Expect `Mixed: 13`, `No positives: 0`, and `Empty: 0`, without changing the fixtures or output probes.

Use **Run** to inspect the Console, then **Submit** to check your work.
