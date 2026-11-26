---
title: "Build lines with escapes and multiple calls"
slug: "assemble-a-two-line-note"
order: 3
language: "c"
lesson_type: "interactive"
runtime: "server"
summary: "Use multiple C printf calls and newline, quote, and backslash escapes."
seo_title: "Build lines with escapes and multiple calls | Learn C Programming"
seo_description: "Print a repair note and a sample folder path with C string escapes."
seo_keywords: ["C programming", "C printf escape sequences", "beginner C exercises"]
---
# Print a repair note

The workshop has finished repairing a radio. Its note needs quotation marks around "ready" and a sample folder path with a backslash. A plain double quote would end the C string; a backslash introduces an **escape sequence**. Use these spellings to include the intended characters:

| Source spelling | What it writes |
| --- | --- |
| `\"` | One double quote |
| `\\` | One backslash |
| `\n` | A newline |

```c run
#include <stdio.h>

int main(void) {
    printf("Radio: ");
    printf("\"ready\"\n");
    printf("Folder: C:\\repairs\n");
    return 0;
}
```

The first call writes `Radio: ` without ending the line. The second adds `"ready"` and a newline. The third writes `Folder: C:\repairs` on the next line. This is only a printed example path; the program does not create or open a folder.

Run it. Three `printf` calls produce two lines because only two of the strings contain `\n`. The next exercise uses the same escapes for a different repair note.
