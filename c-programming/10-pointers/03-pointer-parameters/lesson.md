---
title: 'Demo: Pass an Address to a Function'
slug: pointer-parameters
order: 3
language: c
lesson_type: interactive
runtime: server
summary: Pass a copied pointer value while updating its live pointee.
seo_title: 'Demo: Pass an Address to a Function | Learn C Programming'
seo_description: Pass a copied pointer value while updating its live pointee.
seo_keywords:
- C programming
- pointer parameters
- C beginner exercises
---

# Fix a stock count through its address

![Passing an address copies it to the function parameter without copying the pointed-to integer.](pointer-argument-alias.svg)


An inventory correction needs to change the count held in `main`. Passing an `int` alone would give the function a copy. Passing `&stock` copies its address instead, and `*item` then refers to the original `stock`. The pointer parameter is a copy, but the integer it points to is shared for the duration of the call.

```c run
#include <stdio.h>

void correct_count(int *item) {
    *item += 4;
}

int main(void) {
    int stock = 7;
    correct_count(&stock);
    printf("Stock: %d\n", stock);
    return 0;
}
```

Follow the call in order:

1. `main` creates `stock` with value 7. Evaluating `&stock` produces its address.
2. `correct_count` starts a new invocation. Its local pointer parameter `item` receives a copy of that address, not a copy of the integer object.
3. `*item += 4` follows the copied address and changes `stock` to 11. `main` is waiting, but its `stock` remains alive.
4. The closing brace returns control to `main`. The parameter `item` stops living. `stock` still lives in `main`, so the next statement prints 11.

![Before, during, and after a pointer call: the parameter has its own frame, while the integer stays in main.](pointer-call-lifetime.svg)

C still passes by value here. Saying “the object was passed by reference” hides the important copy: the argument is an address value. Assigning a different address to `item` would change only that local parameter. Assigning to `*item` changes the pointed-to integer instead. This helper requires a pointer to a live, writable `int`; it is not safe to call it with `NULL`, the null-pointer value used when no object is selected. A later lesson shows how to check that case.

A pointer parameter ending its lifetime does not end the pointee's lifetime. The reverse matters too: keeping an address does not keep an object alive. We will return to that distinction after the array-pointer exercise. Next, use two addresses to exchange counts.
