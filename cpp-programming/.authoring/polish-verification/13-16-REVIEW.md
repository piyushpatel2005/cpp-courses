# Modules 13–16 review

## Delivered

Read all 29 numbered lessons in published order, including every coding starter, reference solution, task, and test. Read the four module quizzes and the preceding module's final packing-list lesson, starter, and tests. Made lesson-specific teaching edits in all 29 lesson.md files and added 52 exact-position `// TODO (Task N):` markers across 28 starters. Each task has exactly one marker; no duplicate task sites were needed. Changed only lesson prose and starter comments/whitespace in the course tree.

The prose repairs explain actual code rather than adding template transitions: alias empty-list handling, constexpr probe independence, template argument order, class-template state, virtual dispatch versus slicing, cast failure paths, composition delegation, bit positions, checked-addition sequencing, random-engine state, and project helper dependencies. The final reading lesson now suggests one concrete next extension instead of repeating a scope disclaimer.

## Verified

`verify.py` passed with Apple Clang 21 in C++14 mode:

- 29 lessons, 28 coding lessons, 52 tasks, 52 TODOs.
- All 28 starters have identical non-comment/non-whitespace Clang raw token streams to the supplied baseline.
- 56 native starter/reference programs compile and run. Existing `test.js` checks evaluated in Node produce all-false task vectors for starters and all-true vectors for references.
- All 22 unchanged C++ lesson fences compile and run natively.
- Lesson metadata, numbered task wording/order, and fenced blocks are unchanged.
- References, tests, manifests, and all 20 module quiz files are unchanged.
- Each of project stages 2–5 retains the preceding reference's complete definitions, verified by Clang tokens.

`review-inventory.json` contains every lesson's before/after SHA-256, companion hashes, exact TODO task/line/instruction/reason mapping, concrete before/after prose, prerequisite notes, native outputs, diagnostic messages, test vectors, and cumulative-project continuity evidence. `edit_plan.py` records exact scoped replacements; `verify.py` is replayable. Native binaries and extracted example fences live under `native/`, outside the repository.

## Findings for parent acceptance

- Existing task dependency: 15/03 task 2 cannot exercise its success path before task 1 succeeds. The lesson now says to complete task 1 first; no executable code or assessment semantics changed.
- Existing task dependency: 16/05 `bookLine` calls `loanText`. Replaced the inaccurate claim that every new helper has an independent probe with explicit sequencing and a description of the separate summary path.
- Existing grading is output-only. These checks do not prove use of every requested technique or correctness for all inputs; tests remain protected.
- Concurrent external asset drift exists relative to baseline: the SVG and Excalidraw pairs in 13/05 and 14/02 differ. This agent did not edit those files. Their hashes/drift flags are recorded for the parent to reconcile with the asset owner's work.
- Parent owns real-loader and browser acceptance. Native execution is not browser runtime or UI acceptance.

No commits were made. No solution, quiz, test, image, generator, .authoring, application, or other-course files were edited by this agent.
