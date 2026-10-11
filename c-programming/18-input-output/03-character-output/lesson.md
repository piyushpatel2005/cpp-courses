---
title: "Print Characters with putchar"
slug: character-output
order: 3
language: c
lesson_type: interactive
runtime: server
summary: "Write individual characters to stdout with putchar."
seo_title: "Print Characters with putchar | Learn C Programming"
seo_description: "Write individual characters to stdout with putchar."
seo_keywords: ["C programming", "character-output", "workshop records"]
---

# Write one character at a time

The check-in board needs a two-letter mark. `putchar` writes one character at a time; character literals use single quotes. It will not add a newline for you. This example does not call `getchar`, which reads from stdin.

```c run
#include <stdio.h>
int main(void) {
    putchar('O');
    putchar('K');
    putchar('\n');
    return 0;
}
```

Run it to see `OK` on its own line. The three calls append to the same output stream; a function call does not itself start a new line. `\n` is an escape sequence representing one newline character, even though its spelling uses two characters in your source.

Compare the quotes: `'O'` is a character value, while `"O"` is a string containing a character and its terminator. Use single quotes with `putchar`. The next exercise asks you to build a different two-letter line.
