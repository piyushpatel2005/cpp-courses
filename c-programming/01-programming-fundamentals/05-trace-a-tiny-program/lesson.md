---
title: 'Demo: Trace One Tiny C Program'
slug: trace-a-tiny-program
order: 5
language: c
lesson_type: interactive
runtime: server
summary: Read a complete C program from main to its printed line.
seo_title: 'Demo: Trace One Tiny C Program | Learn C Programming'
seo_description: Read a complete C program from main to its printed line.
seo_keywords:
- C programming
- trace a tiny program
- C beginner exercises
---
# Follow one printed sign

The workshop needs a sign that says `Repair desk open`. This is a complete program, so you can run it without filling anything in. The Run block is a worked example, not an editable exercise. First read the trace below it; then press Run and compare the output.

```c run
#include <stdio.h>

int main(void) {
    printf("Repair desk open\n");
    return 0;
}
```

## Read the parts in order

`#include <stdio.h>` asks the build tools to include the standard input/output header. A **header** supplies declarations: information the compiler needs about names such as `printf`. A function declaration describes how a function can be called; a declaration that supplies type information for the inputs a function accepts is called a **prototype**. It is information for the compiler, not the function doing its work yet.

A **function** is a named piece of work. `main` is the starting function for these programs. In `int main(void)`, `int` says it returns a whole-number status, and `void` says this form takes no arguments. The braces `{` and `}` enclose its body: the statements it runs.

1. Execution enters `main`.
2. `printf("Repair desk open\n");` calls the printing function. Calling means asking that function to do its work. The text inside parentheses is an **argument**, a value passed to the function.
3. The text in double quotes is a **string literal**, meaning text written directly in the source. The quotes themselves do not print. `\n` ends the output line.
4. After `printf` finishes, execution continues at `return 0;`. This ends `main` and reports success to the environment. It does not print a zero.

The semicolons finish the two statements inside `main`. `#include` is a build instruction, not one of those statements, so it has no semicolon.

The output should contain one sign line. In the next exercise, you'll add printing statements yourself.
