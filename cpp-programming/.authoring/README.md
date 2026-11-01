# C++ Programming — authoring and verification

The latest prose, TODO, and SVG review is documented in `POLISH-REVIEW.md`, with final evidence in `polish-verification/`. The initial authoring records below are historical where source hashes differ.

This directory is maintainer-only and excluded by the content loaders. The canonical learner material is `course.md` and the 16 numbered module directories. Authoring is separate from publication: no deployment, gitlink update, or commit was performed.

## Final acceptance

The final source inventory contains 121 lessons: 116 coding, four informational, and one interactive welcome. There are 190 ordered coding task checks, 64 quiz questions (four per module), and 16 SVG diagrams with 16 editable native Excalidraw companions. No lesson title or slug contains Demo or Exercise.

The progression covers output, values/calculations, decisions, loops, functions, strings, collections, references/pointers, records/enums, classes, ownership, algorithms/containers, reusable code/templates/recursion, inheritance, reliability, and a five-stage in-memory library project. LearnCpp and W3Schools informed topic coverage, not copied prose or fixtures. See `coverage-and-sources.md` for research and exclusions.

### Actual checked-out browser runtime

`final-verification/runtime-summary.json` and `runtime-results.jsonl` record the final complete run:

- 379 of 379 jobs accepted; no inventory issues, loader-parity issues, or in-run source drift.
- All 116 safe starters compile/run and fail every intended check.
- All 116 reference solutions pass all 190 task checks.
- One interactive welcome executes and matches its independently authored expected output.
- 110 complete lesson examples and 35 complete quiz examples compile/run without diagnostics. These 145 records are explicitly runtime-only, not independent browser semantic-output assertions. Separate author/reviewer checks evaluated the explanations and quiz answers.
- One compiler probe confirms Clang 8.0.1 with `__cplusplus=201402`.
- Two declaration-only quiz fragments are recorded as skipped, not executable successes.

`first-task-summary.json` and `first-task-results.jsonl` record all 66 multi-task lessons with only task one complete: the exact vector is true followed by false for each remaining task. The three-branch lesson also has a separately verified two-task prefix. Five review counterexamples now fail the intended checks, with exact vectors in `review-mutations-results.jsonl`.

The harness bundles the actual C++ runner/Worker host and AST-extracts the full production OUTPUT test callback. Its preliminary self-tests rejected wrong output, compiler warnings, nonzero exit, wrong test names, and accidental starter success. This is local browser-runtime acceptance, not a claim that every editor, navigation link, quiz UI, or remote deployment was tested.

### Review and rendering

Independent reviewers read all 121 lessons and 64 quiz questions. Their preserved reports describe pre-correction findings. Final corrections escaped the OR table cell, split early branch work into independently checked steps with boundary probes, verified the vector's appended value, added an empty-list case, and tested maximum-template arguments in both orders. Browser rejection and partial-progress records verify these repairs.

Default integer sorting exposed an unresolved `__lttf2` symbol in the bundled library. Both sorting lessons now teach an explicit named comparison, tested through the actual Worker. No application workaround was added.

All 16 diagram pairs have editor roundtrip and visual-review evidence in `diagram-report.json`. The actual image copier ran outside the application checkout. The production MarkdownRenderer was additionally exercised in 26 desktop/narrow preview views, including every corrected lesson, with two real inline C++ runs and an OR-table cell/spelling assertion. Preview CSS is not the full application layout. Renderer records retain scratch screenshot locations; heavy rendered images and bundles are not included here.

### Scope and preservation

This course targets deterministic, single-file C++14. It does not promise stdin, arbitrary multi-file builds, reliable exceptions/file I/O, shared/weak ownership, or C++17+ features. OUTPUT grading observes behavior but cannot establish that a learner used a particular internal technique.

No InterCourses code was written by this task. A broad comparison against the initial application baseline found three test files changed during concurrent work; final git status had no tracked modifications. `application-preservation.json` records the distinction without attributing those changes. The final runtime source/assets themselves had no in-run drift. Existing C course and prior Python work were not edited.

## Repeating checks

Run `verify_structure.py` with the application's backend virtualenv and `PYTHONDONTWRITEBYTECODE=1`. See `RUNTIME-AUDIT.md` for full browser commands and failure replay. Output directories must be new. `prepare-first-tasks.py` builds replay fixtures using retained final inventory plus author edit recipes and review overrides; its generated files go to profile scratch. Saved acceptance fixtures are also retained in `final-verification/first-task-expectations.json`.

`final-verification/learner-source-hashes.json` binds the final learner files. A final whitespace pass removed extra blank lines at EOF in 23 files; `whitespace-only.json` records their exact before/after hashes. Comparing all 379 generated jobs confirms that, apart from derived hashes, only trailing newlines in two test scripts changed. Their four starter/reference jobs were rerun successfully; the final loader checks and full new-tree Git whitespace check passed. The runtime inventory/results/source hashes and partial/mutation fixtures are durable records; their absolute paths describe the machine on which they ran.

The `batch-*` author reports, generator inputs, and native results are historical working material. They predate final integration/review and are not the final acceptance record. Do not blindly rerun an author generator: it can restore superseded text or probes. Use the canonical lesson files and final verification records above.
