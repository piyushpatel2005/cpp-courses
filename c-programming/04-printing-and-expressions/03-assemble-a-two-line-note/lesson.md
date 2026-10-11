---
title: "Demo: Build lines with escapes and multiple calls"
slug: "assemble-a-two-line-note"
order: 3
language: "c"
lesson_type: "interactive"
runtime: "server"
summary: "Use multiple C printf calls and newline, quote, and backslash escapes."
seo_title: "Demo: Build lines with escapes and multiple calls | Learn C Programming"
seo_description: "Use multiple C printf calls and newline, quote, and backslash escapes. Follow a neighborhood repair workshop example."
seo_keywords: ["C programming", "C build lines with escapes and multiple calls", "beginner C exercises"]
---
# Write a lantern pickup note

The lantern's note should include the word "ready" in quotation marks and a pickup route with a visible backslash. Inside a C string, those characters need **escape sequences**: backslash-led spellings that represent particular characters.

| Source spelling | What it writes |
| --- | --- |
| `\"` | One double quote |
| `\\` | One backslash |
| `\n` | A newline |

```c run
#include <stdio.h>

int main(void) {
    printf("Lantern: ");
    printf("\"ready\"\n");
    printf("Shelf \\ pickup\n");
    return 0;
}
```

Trace the three calls. The first writes `Lantern: `, including its trailing space, but no newline. The second continues that line with `"ready"`, then ends it. The third writes the route on a new line.

Run the example. There are three calls but only two output lines. The number of calls does not determine the number of lines; the newlines do. Without the `\n` after `ready`, the route would join the first line.

In the next exercise, the clock needs the same kinds of punctuation, but its own note.
