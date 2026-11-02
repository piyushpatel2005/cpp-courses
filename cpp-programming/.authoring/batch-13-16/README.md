# Modules 13–16 author report

## Delivered

- Authored the expanded frozen inventory: 29 lessons, comprising 28 coding lessons and the final informational `where-to-go-next` lesson.
- Included the late additions: `pass-a-function`, `check-a-derived-type`, and `use-math-functions`. Recursion is lesson 09, composition lesson 07, and diagnosis lesson 07 in their respective modules.
- Each coding lesson has original explanatory prose, an incomplete safe `main.cpp`, complete `solution/main.cpp`, OUTPUT-only `test.js`, and a main.cpp-only `files.yaml`.
- Four module quizzes contain exactly four self-contained questions each, with three options, quoted correct strings, and quoted explanations.
- The cumulative project freezes three Book records before stage generation. Every later starter preserves every completed earlier definition and the prior main-body prefix. Lending and returning use copied trial catalogs, leaving the canonical fixture unchanged for reporting.
- The last lesson is informational, distinguishes C++14 from later standards, states browser scope honestly, and assigns no unsupported practice.

## Verified

Native command: `clang++ -std=c++14 -pedantic-errors <scratch-source> -o <scratch-program>`; compile timeout 45 seconds; execution timeout 5 seconds. Compiler: Apple clang 21.0.0 (clang-2100.1.1.101), arm64 macOS. Node v26.9.0 evaluates tests in a separate `new Function` scope with only OUTPUT, assert, and test. The strict `assert.equal` behavior was checked against LearnWorkspace.tsx lines 717–721; no learner namespace is shared.

- 113 independently compiled and executed programs: 28 starters, 28 first-task-only partials, 28 solutions, 22 complete lesson examples, and 7 complete code-dependent quiz programs.
- No compilation failures, compiler warnings, nonzero exits, or timeouts.
- All 52 starter task checks fail; all 52 solution checks pass.
- Every first-task-only partial passes exactly its first task and no later task. Single-task partials are naturally complete solutions.
- Exact source-preservation checks pass for all four cumulative project handoffs.
- Scoped actual backend-loader verification discovers all 29 lessons and 16 quiz questions. Orders/types match the inventory; starter, solution, and test payloads match disk; the informational lesson has no editor/tests.
- YAML metadata, SEO fields, files manifests, task/test counts, and absence of runnable fences pass the scoped structural checks.

Run the saved audits from `/Users/piyush.patel/IdeaProjects`:

```sh
intercourses/backend/.venv/bin/python cpp-courses/cpp-programming/.authoring/batch-13-16/native-audit.py
intercourses/backend/.venv/bin/python cpp-courses/cpp-programming/.authoring/batch-13-16/backend-loader-audit.py
```

The audits keep compiler artifacts in the profile scratch directory. `native-results.json` includes actual stdout, compile diagnostics, hashes, test results, and expected vectors. `partials.json` preserves every first-task-only source for browser replay. `project-fixture.json` and `project-continuity.json` record the data contract and handoffs. `files.json` enumerates the authored public files and their hashes; it deliberately excludes independently authored diagram assets.

## Assessment limitations and remaining integration

OUTPUT-only checks establish observable results, not whether a learner used the requested technique. Literal output can satisfy them; this is an explicit contract limitation. Tests do not inspect source, ASTs, functions, or learner variables. Multi-check tasks use exact standalone lines, and the destruction-order task compares the complete trimmed output.

Randomness checks compare matching engine states and paired draws with identical seeds/configuration, plus an independent range check. No distribution-specific numeric sequence is assumed. The initial engine-state comparison also ensures the mismatched-seed starter is not accepted merely because a finite sample happens to match.

Native and backend-loader checks are not browser acceptance. The parent owns current browser/WASM execution, frontend-loader acceptance, and diagram integration. In particular the added pointer dynamic_cast lesson needs the parent's actual worker RTTI check; its native success does not establish that capability in the browser.

No application edits, commits, or changes to modules 01–12 were made. The system Python lacked PyYAML; using the application's existing backend virtual environment resolved that local audit prerequisite without installation. No unresolved authoring blocker remains.

## Topic-source mapping

Per contract, parent-verified topic references are LearnCpp's table of contents (`https://www.learncpp.com/`) and the W3Schools C++ tutorial (`https://www.w3schools.com/cpp/`). These map topics, not borrowed prose or task fixtures:

| Section | Topic mapping |
| --- | --- |
| 13 Reusable Code | namespaces, aliases, constexpr, assertions, function/class templates, operator overloads, function pointers, recursion |
| 14 Inheritance | derived construction, virtual dispatch, abstract bases, slicing, virtual destruction, checked pointer downcasts, composition |
| 15 Reliable Small Programs | binary flags/masks, numeric limits, status-based validation, seeded engines/distributions, cmath, diagnostic tracing |
| 16 Reading Club | original synthesis of structs, vectors, references, non-owning pointers, guards, boolean status, reductions, and string streams |

A supplemental primary draft search checked the vocabulary of polymorphic destruction/casts against the public C++ draft at `https://eel.is/c++draft/`; it was not treated as evidence that later-standard features belong in C++14. Direct extraction through the available extraction backend was unavailable. All authored examples were independently checked under the required C++14 compiler mode instead.
