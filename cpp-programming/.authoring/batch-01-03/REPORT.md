# Batch 01–03 authoring and native-verification report

## Delivered scope

Authored exactly the frozen inventory's first three modules:

- `01-first-steps`: 8 lessons (1 interactive, 1 informational, 6 coding), plus a four-question quiz.
- `02-values-and-calculations`: 8 coding lessons, plus a four-question quiz.
- `03-decisions`: 8 coding lessons, plus a four-question quiz.

There are 24 lessons, 22 coding workspaces, 35 ordered task checks, and 12 quiz questions across three quizzes. Original learner prose, worked examples, fixtures, starter programs, solutions, tests, and question rationales are complete. Lesson types, orders, directories, and slugs match `.authoring/inventory.json` exactly. No lesson title or slug contains Demo or Exercise.

Each coding lesson has an incomplete, safe `main.cpp`, a passing `solution/main.cpp`, `test.js`, and a `files.yaml` exposing only `main.cpp`. The welcome has one runnable C++ fence and matching `tests.yaml`; the reading lesson has no starter or tests. Metadata explicitly supplies C++, the required dispatch label, lesson type, summary, and lesson-specific SEO.

No application sources, other modules, course manifest, diagrams, or commits were changed. Diagram integration, actual WASM/browser execution, and both application loaders remain the parent's acceptance responsibilities.

## Evidence

- `summary.json`: machine-readable counts and acceptance status.
- `native-results.json`: actual stdout, stderr, compiler diagnostics, code hashes, and exact task vectors for all 57 coding states.
- `test-vectors.json`: replayable sources for every cumulative task prefix, including starters and solutions.
- `inline-results.json`: 32 native executions covering all authored C++ lesson fences and quiz snippets. The declaration-only logical quiz snippet is wrapped in `main` solely for the author audit.
- `edge-case-results.json`: 18 additional executions for unselected branches, age boundaries, switch fallback, ticket combinations, and logical quiz alternatives.
- `structure-results.json`: inventory/type/metadata/file-manifest/task-count checks for every lesson.
- `authored-files.json`: exact generated content paths.
- `final-file-manifest.json`: complete owned source/report snapshot with file sizes and SHA-256 hashes; excludes itself to avoid a recursive hash.

### Native results

Compiled with Apple Clang 21.0.0 using `-std=c++14 -Wall -Wextra -pedantic-errors`. Compilation has a 45-second timeout; each program execution has a five-second timeout. All actual programs terminated successfully.

Every starter fails **every** task check. Every solution passes **every** task check. Every intermediate cumulative task prefix has the exact expected vector: completed leading tasks pass and later tasks fail. This includes every first-task-only partial for multi-task lessons, not just a representative sample.

Tests execute in Node v26.9.0 through `new Function('OUTPUT', 'assert', 'test', ...)`, separately from learner programs. The strict `assert.equal` behavior follows the inspected implementation in `LearnWorkspace.tsx` (lines 717–721). Only captured output is supplied; tests have no learner functions, variables, source inspection, or Python access. Tests assert exact standalone lines rather than ambiguous substrings.

The runnable welcome output matches its stored expected output. All lesson examples compile. Nine code-output quiz predictions were checked against actual output; the logical-expression quiz's three answer candidates were separately executed and confirmed false, false, true. Other questions ask taught concepts rather than predicting execution.

`-Wall` reports unused supplied fixture variables in some incomplete starters and the declaration-only quiz snippet; these are nonfatal author-audit diagnostics, retained in evidence. Reference solutions are complete. Compiler diagnostics were kept separate from program stdout; actual browser diagnostic behavior remains a browser-audit concern.

### Limits of grading

OUTPUT-only tests verify these observable fixtures, not the requested technique. A learner can hardcode the expected output, omit an unselected branch, or avoid the intended operator and still pass a fixed-output check. Lesson text explicitly requests the intended constructs. The extra author-side branch probes validate the reference solutions; they are **not** presented as stronger learner grading. No source/AST inspection was added.

Native acceptance is not browser acceptance, loader acceptance, or publication. No such claim is made here.

## Teaching and prerequisite review

Read the human-reviewed Python first-steps message/variable lessons and values/arithmetic lessons for pacing, small edits, and Run/Submit onboarding. Authored ordinary community-event contexts instead of copying their narrative or examples. New-mechanism lessons contain patient explanations, distinct worked examples, and small observable changes. First editor use is explicit. Result variables have supplied output probes so calculations do not secretly require separate logging work.

Prerequisites progress through output → source structure → variables/assignment → types/constants → arithmetic/division/conversion/formatting → comparisons/logic → branches/switch/conditional values. New notation is explained locally, including `<string>`, `std::boolalpha`, `static_cast<double>`, `<iomanip>`, `std::fixed`, and `std::setprecision`. No loops or learner-defined helpers are assumed. All programs are C++14, single-file, deterministic, and use fixed in-memory data. No stdin, filesystem, exceptions, unsupported ownership types, concurrency, or newer-standard syntax is authored.

## Topic-source mapping (private)

The parent contract records research against LearnCpp and W3Schools. These mappings document topical coverage, not copied prose and not a claim of a separate source-fetch pass by this author:

| Module | LearnCpp topic families | W3Schools topic families |
| --- | --- | --- |
| First Steps | Program structure, statements, iostream, comments, variables, initialization and assignment | Syntax, output, comments, variables |
| Values and Calculations | Fundamental types, constants, arithmetic, integer division, explicit conversion, output formatting | Data types, constants, operators, type conversion |
| Making Decisions | Relational/logical operators, if/else, chained conditions, switch, conditional operator | Comparisons, logical operators, conditions, switch, short-hand selection |

Parent-checked source roots: `https://www.learncpp.com/` and `https://www.w3schools.com/cpp/`.

## Reproduction and issues

Run from the exact workspace `/Users/piyush.patel/IdeaProjects`:

```sh
PYTHONDONTWRITEBYTECODE=1 /Users/piyush.patel/IdeaProjects/intercourses/backend/.venv/bin/python /Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming/.authoring/batch-01-03/audit.py
PYTHONDONTWRITEBYTECODE=1 python3 /Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming/.authoring/batch-01-03/edge_cases.py
```

Native executables and extracted probes are isolated under `/Users/piyush.patel/.hermes/profiles/curriculum-dev/cache/scratch/cpp-batch-01-03-native`.

Initial discovery found the frozen inventory under `.authoring/inventory.json`, not the course root. System Python did not contain PyYAML; the existing application backend interpreter supplied it for read-only YAML validation. Neither issue required installation or application modification. No unresolved authoring blocker remains.

`build.py` and `finish.py` retain the original authoring data and generator. Do not rerun the generator after the parent's diagram/editorial integration without reconciling those changes first: it regenerates `lesson.md` from its original content. The audit reads actual current lesson and assessment files, so it can be replayed without regenerating content.
