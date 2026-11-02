# C++ Programming sections 01–08: read-only review

Course root: `/Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming`

## Significant findings

### 1. OR's first-introduction table is malformed

Path: `/Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming/03-decisions/02-combine-conditions/lesson.md:19`

The row `| `||` | OR | At least one side is true |` leaves both pipes unescaped. Parsing with the application's installed remark-parse + remark-gfm produces five cells rather than the table's three: backtick, empty, backtick, OR, explanation. The operator and its meaning are no longer in their intended columns at the point where the beginner learns this notation.

Minimal correction: escape both pipes inside the code span (`\|\|`). Evidence: `render-table.mjs`, `table-parse.json`.

### 2. First multi-branch assignments bundle every branch into one task, but observe only one branch

Paths:
- `/Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming/03-decisions/04-choose-an-alternative/lesson.md:44`
- `/Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming/03-decisions/04-choose-an-alternative/main.cpp`
- `/Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming/03-decisions/04-choose-an-alternative/test.js:1`
- `/Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming/03-decisions/05-choose-between-ranges/lesson.md:45`
- `/Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming/03-decisions/05-choose-between-ranges/main.cpp`
- `/Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming/03-decisions/05-choose-between-ranges/test.js:1`

The first if/else assignment requires both alternatives as one checkbox; the next requires Child/Teen/Adult as one checkbox. There is no learner-visible checkpoint for completing an earlier branch. More importantly, ordinary incomplete conditional programs pass: an implementation containing only the Full branch passes the former, and `if (age < 18) { category = "Teen"; }` passes the latter while omitting both Child and Adult behavior. These are not hardcoded-output attacks; the available probes never execute the missing paths.

Minimal correction: keep these lessons/routes but scaffold the decision and split the branch additions into ordered tasks, retaining a Pending fallback for unfinished paths. Supply explained caller/probe scaffolding that exercises below-capacity and full cases, and child/middle/adult cases including 13 and 18. Give each branch its own output check. Do not require the learner to invent untaught function/loop syntax merely to exercise those probes. At minimum, additional supplied cases must reject the demonstrated incomplete chains; task splitting is the patient-pacing repair.

Evidence: `mutation-results.json`, `mutants/missing_available/`, `mutants/missing_child_adult/`. Both mutants compiled as C++14 and passed their authored output checks in a separate Node scope.

### 3. Vector append task never observes the requested appended value

Paths:
- `/Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming/07-collections/02-grow-a-vector/lesson.md:40`
- `/Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming/07-collections/02-grow-a-vector/main.cpp:6`
- `/Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming/07-collections/02-grow-a-vector/test.js:1`

Task 1 requests appending 9, but its supplied probe prints only the vector size. Replacing the reference's `morning.push_back(9)` with `morning.push_back(0)` passes both task checks. Thus a routine wrong-value mistake earns completion despite using the requested API.

Minimal correction: retain the size probe and add a supplied, guarded probe for the third element; have Task 1's existing test assert both size 3 and appended value 9. Update the expected-output guidance and reference probe together. This remains one learner action and one checkbox; the guard keeps the starter runnable.

Evidence: `mutation-results.json`, `mutants/wrong_append/`.

## Coverage and boundaries

- Read all 60 lessons in sections 01–08 in order, their 32 quiz questions, and all starter/reference/test/manifest text in those sections. Actual lesson paths match the frozen inventory.
- Compiled and executed all 77 complete C++ lesson/quiz fences using native clang++ with `-std=c++14`; no compile/run failures. Checked observed outputs against accompanying prose and quiz answers. Partial conceptual snippets were read, not treated as standalone executables.
- Compared nine diagram captions with their actual SVG labels and fixtures. No significant caption mismatch found. Did not claim pixel/layout acceptance.
- No additional significant untaught-syntax or factual defects found in this scope. The missing explicit return from main in later examples is valid; it was not reported as a correctness defect.
- Outcome-only grading is the known runtime contract, not a newly discovered blocker. Findings 2 and 3 concern avoidable missing behavioral probes within that contract, not demands for unsupported source/AST grading.
- No course or application files modified. No browser session used. Final source hashes matched the initial scoped snapshot.

## Evidence files

- `inventory.json`: initial SHA-256 snapshot of all 343 scoped files.
- `reviewed-paths.json`: 334 read paths with SHA-256 and review mode (editable Excalidraw companions were not reviewed).
- `verification.json`: coverage totals and frozen-inventory agreement.
- `example-results.json` and `example-checks/`: native example outputs and extracted runnable sources.
- `mutation-results.json` and `mutants/`: exact failing-behavior submissions that nevertheless pass authored checks.
- `table-parse.json` and `render-table.mjs`: installed Markdown parser evidence.
- `01-first-steps.txt` through `08-references-and-pointers.txt`: ordered source-review bundles.
