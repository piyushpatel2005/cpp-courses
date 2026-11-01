---
title: "Change a Message"
slug: "change-a-message"
order: 2
language: "cpp"
runtime: "pyodide"
lesson_type: "coding"
summary: "Edit a quoted message without changing the surrounding C++ instruction."
seo_title: "Change a Message | C++ Programming"
seo_description: "Edit a quoted message without changing the surrounding C++ instruction."
seo_keywords: ["C++14", "change a message", "First Steps"]
---

A community room needs a short opening notice. The program in **main.cpp** already runs, but its message says `Room closed`. Your first change is only to the words inside the double quotes.

Look at a different notice:

```cpp
#include <iostream>

int main() {
    std::cout << "Library open" << "\n";
    return 0;
}
```

This prints `Library open`. The spaces inside the quotes belong to the message. The spaces around `<<` make the code easier to read but are not printed. Keep both pairs of double quotes, both `<<` operators, and the semicolon. These are C++ notation, not part of the notice.

In the editor, replace the words `Room closed` while leaving their surrounding quotes in place. Keep the separate `"\n"` unchanged: its backslash and `n` tell C++ to end the output line. Pressing Enter inside the quoted message would split the source line instead and cause an error.

## Your Tasks

1. Change the message to print exactly `Community room open`.

Press **Run** to compile and run your edited **main.cpp**. Read the Console and compare spelling, capitalization, and spaces with the requested line. Then press **Submit** to check your answer. If the compiler reports an error, first look for a missing quote or semicolon near the edited line. You do not need to change `main` or add any new files.
