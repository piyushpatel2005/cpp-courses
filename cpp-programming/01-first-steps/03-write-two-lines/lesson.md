---
title: "Write Two Lines"
slug: "write-two-lines"
order: 3
language: "cpp"
runtime: "pyodide"
lesson_type: "coding"
summary: "Write two output statements and give each message its own line."
seo_title: "Write Two Lines | C++ Programming"
seo_description: "Write two output statements and give each message its own line."
seo_keywords: ["C++14", "write two lines", "First Steps"]
---

An announcement is easier to scan when its heading and location are on separate lines. A C++ program does not automatically move to a new line after every output statement. You choose where line breaks go.

Here is a complete two-line notice for a different event:

```cpp
#include <iostream>

int main() {
    std::cout << "Repair cafe" << "\n";
    std::cout << "Workshop 2" << "\n";
    return 0;
}
```

The first statement sends a message and a newline to `std::cout`. That newline is what puts `Workshop 2` below the heading. Writing the statements on separate source lines would not, by itself, separate their output. These instructions run from top to bottom, so reversing the statements would also reverse the two Console lines.

The editor supplies the surrounding program, but leaves the two output statements for you to write. Put each statement at its matching comment, between the opening `{` and closing `}` of `main`, before `return 0;`. A line beginning with `//` is a note for the reader; it is not an output instruction.

## Your Tasks

1. At the first comment, write a statement that prints `Book swap` followed by a newline.
2. At the second comment, write a statement that prints `Room 4` followed by a newline.

Press **Run** and check that the Console contains two lines in that order, not two messages stuck together. Then **Submit**. You can finish the first statement and submit before writing the second; its check is independent.
