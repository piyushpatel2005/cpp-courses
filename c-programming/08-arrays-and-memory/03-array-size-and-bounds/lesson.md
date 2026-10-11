---
title: 'Demo: Count Array Slots Safely'
slug: array-size-and-bounds
order: 3
language: c
lesson_type: interactive
runtime: server
summary: Use sizeof on a local array to compute its element count and avoid one-past-end access.
seo_title: 'Demo: Count Array Slots Safely | Learn C Programming'
seo_description: Use sizeof on a local array to compute its element count and avoid one-past-end access.
seo_keywords:
- C programming
- array size and bounds
- C beginner exercises
---

# Count the bins before indexing

![Array indexes start at zero; five integer elements use indexes zero through four.](array-indexed-slots.svg)


There are five screw counts in this array, at indexes 0 through 4. Index 5 is outside it, and C will not check for you. To find the count without repeating the number 5, divide the size of the whole local array by the size of one element. `sizeof screws` counts bytes in the whole array, while `sizeof screws[0]` counts bytes in one element. Their quotient counts elements without assuming an `int` has a particular byte size.

The result has type `size_t`, an unsigned integer type used for sizes and counts; `printf` displays it with `%zu`. An empty `[]` in this initialized declaration lets C count the five initial values for you.

```c run
#include <stdio.h>

int main(void) {
    int screws[] = {2, 4, 6, 8, 10};
    size_t count = sizeof screws / sizeof screws[0];
    printf("Bins: %zu\n", count);
    printf("Last bin: %d\n", screws[count - 1]);
    return 0;
}
```

`count - 1` is the last valid index here because the array is nonempty. If the last two initial values were removed, the count would be 3 and the last value would be 6. Trace that variation on paper rather than changing this read-only example. This calculation works while `screws` is an array in the current scope. A function receiving it as a parameter needs the count passed separately.
