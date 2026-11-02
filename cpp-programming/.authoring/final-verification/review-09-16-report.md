# Read-only review: C++ Programming sections 09–16

Course root: /Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming

## Outcomes

No blocking reference-code or lesson-correctness defect found. Two significant assessment-coverage defects are reproducible below. They concern missing behavioral cases, not the acknowledged inability of output-only grading to enforce a technique.

Read all 61 lessons and 32 quiz questions in inventory order, plus all 60 coding starters, references, and test.js files. Loaded the authoring contract and inventory and the requested review/authoring/humanizer skills. Reviewed seven SVGs' text and their independent-fixture captions for conceptual meaning; did not visually certify diagram geometry or rendered UI.

Compiled and executed all 69 complete C++ fenced programs found in these lessons/quizzes with native clang++ -std=c++14: no compilation or execution failures. All 15 complete quiz programs produced output consistent with their authored answer/explanation (the recursion question asks why execution stops rather than asking for its output). This is native supplemental evidence, not browser acceptance; parent owns the source-hash-bound browser audit.

Confirmed all four cumulative project handoffs retain the previous reference's complete pre-main definitions byte-for-byte, including the canonical fixture. The trial copies leave the final report data unchanged. No significant ownership, unique_ptr/move, iterator endpoint, capture-lifetime, template explanation, virtual destruction, pointer dynamic_cast, arithmetic guard, or random repeatability defect found in the stated small-fixture contracts.

## Significant findings

### 1. Empty-list safety requirement is never exercised

- `13-reusable-code/02-name-a-type/lesson.md:38` explicitly requires firstTitle to return "none" for an empty list.
- `13-reusable-code/02-name-a-type/main.cpp:14–15` calls it only with {"Harbor", "Orchard"}; `test.js:6` checks only First: Harbor.
- Replaced the reference's guarded return with `return titles.front();` in scratch. Both authored task checks still pass. This omits the required empty guard and makes the helper unsafe for that specified input. The unsafe empty invocation was NOT executed.
- Minimal fix: add a supplied `Empty first: ` probe calling `firstTitle(ReadingList{})` in starter and reference; add `Empty first: none` to the existing task-2 test. Keep two tasks/two test rows. Correct reference was separately run on an empty list and returned none.

### 2. Template comparison task accepts a function that never compares

- `13-reusable-code/05-write-a-function-template/main.cpp:7–8` supplies only pairs where the second argument is larger.
- `13-reusable-code/05-write-a-function-template/test.js:2–3` checks only those two results.
- Scratch replacement `return b;` passes the complete authored task. Safe reversed-argument probes return `3 1.5` instead of the required `9 2.5`. This is a concrete incorrect generic maximum implementation accepted because of one-sided fixtures, not literal-output cheating.
- Minimal fix: retain existing probes and add reversed pairs, e.g. larger(9, 3) and larger(2.5, 1.5), to starter/reference and the same existing task test. An equality probe is useful but not needed to expose this defect.

## Evidence and scope

- `reviewed-paths.json`: 288 reviewed source paths, SHA-256 hashes and line counts; includes lesson/quiz/code/tests and diagram text sources.
- Eight module `.txt` files: ordered reading bundles.
- `fence-runtime.json`: native compile diagnostics, exit status and stdout for all 69 complete fences.
- `project-handoffs.json`: all four exact-definition retention checks.
- `coverage-counterexamples.json`: unchanged authored test.js outcomes for the two incorrect implementations (small Node equal/test shim; not the production callback).
- `contrasting-probes.json`: safe reversed comparisons and correct-reference empty lookup.
- Generated C++ probes and binaries are in this same scratch directory.

No course or application files were edited, and no commits were made. Final hash comparison found no drift in the 288 inventoried source paths during this review. Full starter/reference native acceptance and full browser grading are the parent's separate audits. No new workflow skill was needed; this followed the existing course-reviewer workflow.
