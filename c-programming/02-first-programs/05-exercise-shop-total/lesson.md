---
title: "Exercise: Calculate a Shop Total"
slug: exercise-shop-total
order: 5
language: c
lesson_type: coding
runtime: server
summary: "Use integer variables and arithmetic to calculate a purchase total."
seo_title: "Exercise: Calculate a Shop Total | Learn C Programming"
seo_description: "Use integer variables and arithmetic to calculate a purchase total."
seo_keywords: ["C programming", "C exercise shop total", "learn C for beginners"]
validation_rules:
  - type: equals
    target: output
    value: "Total: 21"
    message: "Print exactly 'Total: 21' (ignoring surrounding whitespace)."
hints:
  - "Compute price * quantity - discount and use %d to print the integer."
---
# Total after the discount

A market stall charges 6 for each item. A customer buys 4 items and receives a discount of 3 from the whole purchase. Calculate the receipt rather than putting the finished answer directly into the print call.

The starter supplies `price`, `quantity`, and `discount`, plus a print call that reads `total`. Its temporary addition uses all three values but gives the wrong receipt total, 13. Replace that expression while keeping the program runnable.

## Your Task

1. Replace the initial value of `total` with an expression using `price`, `quantity`, and `discount` to calculate the purchase total after the discount.

Edit `main.c`, press Run, and check for `Total: 21`. Then Submit. Multiplication happens before subtraction, so calculate the cost of all four items before subtracting the one discount.

The check compares the receipt text, not the expression. Make sure your calculation uses the supplied variables; writing 21 directly would skip the practice.
