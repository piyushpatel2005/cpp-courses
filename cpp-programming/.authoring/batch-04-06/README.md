# Modules 04–06 authoring report

## Outcome and scope

Authored the frozen inventory's 22 lessons: 04-loops (8), 05-functions (8), and 06-strings (6). There are 21 coding lessons, one informational introduction, 29 ordered coding tasks, and exactly 12 quiz questions (four per module).

Each coding lesson has `lesson.md`, safe incomplete `main.cpp`, `solution/main.cpp`, separate OUTPUT-only `test.js`, and `files.yaml` exposing only `main.cpp`. The informational loop introduction has no starter, assessment, hints, or task section. All lesson metadata includes explicit cpp/pyodide dispatch, the frozen slug/order/type, summary, and topic-specific SEO. New mechanism explanations precede tasks; loop concepts precede loop syntax. Worked examples are ordinary non-runnable C++ fences with different fixtures from assessed work.

Only these module source files and this private report directory were authored. `files.json` lists the exact 121 authored module files and their SHA-256 values. Diagram assets appearing concurrently in these modules belong to the parent diagram pass and are deliberately excluded from that file list. No app source, other modules, course manifest, frozen inventory, contract, or Git history was modified.

## Native execution evidence

`native-results.json` retains exact stdout, stderr, source hashes, exit codes, and ordered check results for 75 actual native executions:

- 21 safe starters: all 29 task checks fail as intended.
- 21 complete solutions: all 29 task checks pass.
- 8 first-task-only variants, covering every multi-task lesson: exactly `[true, false]`.
- 19 complete worked-example programs: compiled and executed.
- 6 code-bearing quiz programs: compiled and executed; each stdout matches the selected quiz answer.

Compiler: Apple clang 21.0.0, using `clang++ -std=c++14 -pedantic-errors`. Each execution has a five-second timeout. Grading used Node v26.9.0 with `new Function('OUTPUT', 'assert', 'test', testSource)` in a scope separate from the learner program. `assert.equal` uses strict equality, matching the actual `LearnWorkspace.tsx` implementation inspected at lines 717–721. Single-task tests compare complete trimmed output; multi-task tests check exact standalone lines, including exactly one occurrence of each expected line. No learner variable/function, source, AST, `py()`, or other runtime access occurs in published tests.

Audit script: `/Users/piyush.patel/.hermes/profiles/curriculum-dev/cache/scratch/audit_cpp_04_06.py`.
Authoring fixture script: `/Users/piyush.patel/.hermes/profiles/curriculum-dev/cache/scratch/author_cpp_04_06.py`.
Native binaries and partial sources: see the exact scratch directory in `native-results.json`. Scratch data is temporary; durable stdout/test vectors and task replacement fixtures are retained here.

`author-fixtures.json` preserves task changes and expected outputs so partial submissions can be reconstructed without guessing. Do not rerun the generator over parent-integrated prose or diagram links without reviewing changes first.

## Source and metadata checks

`static-checks.json` records validation of all 22 lesson front matters against the inventory, all single-tab manifests, all required SEO fields, task/test counts, no prohibited title/slug naming, no runnable fences, no prohibited execution APIs in published C++ files, and all 12 quiz schemas. Body lengths including examples/tasks are 258–319 whitespace-separated words. Six code-dependent quiz answers were checked against actual native stdout.

The initial informational-file audit assumed only `lesson.md` and encountered concurrently added parent diagram companions. The corrected audit allows assets but still rejects editor/test/solution payloads for informational lessons. The system Python lacked PyYAML; static checks used the already installed application backend virtual environment instead. Neither issue required changing another author's files.

## Topic/source mapping

These mappings use the topic references already researched by the parent, as specified in the contract; they are not claims of an independent fresh source review. All prose, code fixtures, questions, and task sequences in this batch were written originally.

| Module | Topic mapping | Parent-provided reference families |
| --- | --- | --- |
| 04 Repeating Work | conceptual repetition, while, for, accumulation, do-while, break/continue, nested loops | LearnCpp control-flow/loop chapters (`https://www.learncpp.com/`); W3Schools C++ loops (`https://www.w3schools.com/cpp/`) |
| 05 Functions and Scope | return values, parameters/arguments, void, local scope/by-value copies, declarations, defaults, overloads | LearnCpp function and scope chapters; W3Schools C++ functions |
| 06 Working with Text | std::string, concatenation, bounded indexing, size_t, find/npos/substr, mutation, in-memory extraction and getline | LearnCpp string and stream topics; W3Schools C++ strings; frozen contract's supported-stream boundary |

The first two Python Basics sections were sampled for patient progression and explicit Run/Submit instructions. Their narrative, prose, fixtures, naming, and erroneous examples were not copied.

## Pedagogical and grading boundaries

- No arrays, collections, custom classes, or references are introduced here. Functions start in module 05 and std::string in module 06.
- `std::size_t`, method-call dots, zero-based indices, `npos`, `substr` count semantics, `void`, declaration syntax, overload selection, and stream conditions are explained locally before use.
- The string search task keeps a not-found guard. Its separate substring helper has an explicitly valid-position contract, allowing the second task to be independent of the first.
- Streams are prefilled `std::istringstream` objects only. No keyboard stdin, `cin`, filesystem, exceptions, or unsupported standards are used. `getline` reads its own fresh stream; the mixed-extraction newline issue is explained without assigning an untaught fix.
- Whole-number money uses cents. No implementation-dependent outputs, addresses, unsafe placeholders, infinite loops, or intentionally invalid C++ were executed.
- Output grading establishes observable results, not implementation technique. Literal answers could satisfy OUTPUT tests. In particular, the declaration lesson supplies a valid declaration/definition arrangement and assesses completing the body through its declared interface; it does not claim to prove declaration placement from output.

## Parent acceptance still required

Native C++ and static YAML/source checks are complete. Actual browser WASM execution, frontend/backend loader acceptance, application Run/Submit UI behavior, diagram insertion/rendering, and final post-integration hashes belong to the parent pass and are not claimed here. Diagram files and later prose integration can legitimately change module hashes after this report.

## Private report files

- `README.md`: this report and scope/limitations.
- `files.json`: exact authored module file list and hashes.
- `author-fixtures.json`: original lesson/task fixtures and ordered replacement recipes.
- `native-results.json`: all 75 actual execution outputs and grading vectors.
- `static-checks.json`: metadata, inventory, source, and quiz checks.
