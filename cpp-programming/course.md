---
slug: cpp-programming
image: cover.svg
title: "C++ Programming"
description: "Learn C++ step by step: write small programs, work with data and objects, and build an in-memory library catalog."
language: cpp
execution_mode: server
level: Beginner
format: Interactive Lessons
sort_order: 2
summary: "A hands-on introduction to C++ with browser coding, visual explanations, section quizzes, and a growing final project."
seo_title: "C++ Programming: A Practical Beginner Course"
seo_description: "Start with your first C++ message, then learn functions, collections, pointers, classes, ownership, and algorithms through small coding tasks."
seo_keywords: [C++ programming, beginner C++, C++14, functions, classes, pointers, standard library]
modules:
  - slug: first-steps
    title: "First Steps"
    sort_order: 1
  - slug: values-and-calculations
    title: "Values and Calculations"
    sort_order: 2
  - slug: decisions
    title: "Making Decisions"
    sort_order: 3
  - slug: loops
    title: "Repeating Work"
    sort_order: 4
  - slug: functions
    title: "Functions and Scope"
    sort_order: 5
  - slug: strings
    title: "Working with Text"
    sort_order: 6
  - slug: collections
    title: "Arrays and Vectors"
    sort_order: 7
  - slug: references-and-pointers
    title: "References and Pointers"
    sort_order: 8
  - slug: records
    title: "Structs and Enumerations"
    sort_order: 9
  - slug: classes
    title: "Classes and Objects"
    sort_order: 10
  - slug: ownership
    title: "Lifetime and Ownership"
    sort_order: 11
  - slug: algorithms-and-containers
    title: "Algorithms and Containers"
    sort_order: 12
  - slug: reusable-code
    title: "Reusable Code"
    sort_order: 13
  - slug: inheritance
    title: "Inheritance and Polymorphism"
    sort_order: 14
  - slug: reliable-programs
    title: "Reliable Small Programs"
    sort_order: 15
  - slug: reading-club-project
    title: "Project: Reading Club Library"
    sort_order: 16
---

You do not need to know another programming language to start here. Your first program prints a message. You will change that message, store a few values, and gradually turn those small steps into programs that make decisions, repeat work, and organize data.

Each new idea comes with an explanation and a small example. Most lessons then give you an editor with unfinished code. A comment such as `// TODO (Task 1): ...` marks the place to make your change. Some tasks ask you to replace a temporary value or return statement; others leave space for new code. The comment tells you which to do.

Work through the numbered tasks, run the program to see what changed, and submit it to check your results. Use a reference solution to compare approaches if you get stuck. You do not need to memorize it.

## The route through the course

Start with messages, variables, calculations, conditions, and loops. Then use functions to give pieces of work names, strings to handle text, and arrays and vectors to keep related values together.

The middle of the course slows down for references, pointers, object lifetimes, and classes. Diagrams help distinguish an object from a name, a pointer from its target, and an owner from the resource it manages. You will use standard containers and `std::unique_ptr` so that manual memory management is not the default way to write your programs.

Later sections introduce library algorithms, lambdas, templates, recursion, and virtual functions. Small practical tasks bring ideas together along the way. The final project builds an in-memory reading-club catalog in stages: store books, find them, lend and return them, and print a useful report.

Every section ends with a short quiz. Code questions include the code you need, so you do not have to remember the values from an earlier lesson.

## Working in the browser

You can complete the coding lessons here without installing a compiler. Each task uses one `main.cpp` file and supplied values rather than live keyboard input. Program data starts fresh on each run; the catalog project does not save books between runs.

The lessons use the C++14 features available here. After the course, you can move to a local compiler to try newer language standards, multi-file builds, terminal input, disk files, and exceptions. The final reading lesson explains how those topics fit into your next steps.

Read the explanation, try the change yourself, and inspect the output before opening a solution. If the result is wrong, compare what the program did with what you expected one step at a time. That habit matters more than finishing quickly.
