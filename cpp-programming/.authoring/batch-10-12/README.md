# Modules 10–12 authoring report

## Delivered

- `10-classes`: 9 coding lessons, including the added `grant-a-friend-access`; basket is lesson 09.
- `11-ownership`: 6 coding lessons.
- `12-algorithms-and-containers`: 12 coding lessons, including deque and list; packing list is lesson 12.
- 27 coding lessons, 37 ordered task checks, and 12 self-contained quiz questions (exactly four per module).
- Every lesson supplies `lesson.md`, safe incomplete `main.cpp`, `solution/main.cpp`, OUTPUT-only `test.js`, and `files.yaml` exposing only `main.cpp`.
- 150 authored content files are enumerated exactly in `files.txt`; their audit-time SHA-256 values appear in `native-checks.json`.
- All titles, slugs, types and orders match the expanded frozen inventory. No application changes or commits.

The separate parent diagram pass may add files and edit lesson Markdown. Its assets are not counted as this batch's authored files. Report hashes are an audit-time snapshot, not a lock against later parent integration.

## Verification performed

Actual compiler: Apple clang 21.0.0, target arm64-apple-darwin27.0.0. Node v26.9.0.

Each case was compiled with `clang++ -std=c++14 -pedantic-errors` and executed with a five-second process timeout. Compiler calls have a 45-second timeout. All 97 cases compiled and ran successfully:

- 27 starters: every task check fails.
- 27 solutions: every task check passes.
- 10 intermediate cumulative task prefixes: exactly the completed prefix passes, with all later checks failing. This covers every intermediate prefix in all multi-task lessons, including both prefixes in the three-task packing practical.
- 27 complete worked-example programs: actual stdout matches the explanation's stated result.
- 6 code-dependent quiz programs: actual stdout matches the selected answer. The other six questions are conceptual and self-contained.

The 64 graded programs were evaluated by a separate Node `new Function('OUTPUT', 'assert', 'test', ...)` scope with no access to learner variables or source. `assert.equal` uses strict inequality for rejection, matching the current `LearnWorkspace.tsx` OUTPUT assertion implementation inspected at lines 717–721. The test files contain only top-level `test` calls and `assert.equal` checks on exact standalone output lines, except the destructor task which checks the entire trimmed trace in order.

The actual backend `_load_lesson_dir` and `_load_module_quiz` functions parsed all assigned lessons and quizzes. Assertions verified language, explicit runtime/type, slug/order, starter/solution tabs, loaded test payloads, SEO fields, task/test counts, and all four quiz entries per module. The loader audit is scoped directly to the assigned modules, independently of other authors' in-progress manifests.

Detailed stdout, compile commands, compiler diagnostics, expected vectors, actual vectors, selected quiz answers, and hashes are saved in `native-checks.json`. There are no failed cases.

## Teaching and safety choices

- Prose teaches new notation before use, with a distinct worked example and smaller assessed task. Worked examples are ordinary `cpp` fences, not unverified runnable fences.
- Classes cover access labels, constructors and initializer lists, invariant guards, const members, composition, class constants with a C++14 out-of-class definition, value copying, and narrow friendship. Friendship is explicitly exceptional; the example and task borrow const objects and preserve private fields.
- Raw `new`/`delete` receives one short recognition lesson with complete cleanup already supplied in the starter. No unsafe incomplete allocation path is run. RAII, `make_unique`, unique ownership, safe moved-from checks and the rule of zero are the preferred design path.
- Copies involve ordinary string/vector members; no owning raw-pointer copy example is used.
- Iterator half-open ranges, past-the-end safety, lambda parameters/captures, `auto`, map key/value iterator members, deque ends, and list iterator restrictions are explained locally.
- No exceptions, clocks, shared ownership, stdin, filesystem operations, multiple translation units, or post-C++14 features are required.

## Source/topic mapping

The binding contract records parent-checked topic research against LearnCpp's table of contents and W3Schools C++ tutorial. This batch uses those as topic coverage references, not as source prose or copied exercises:

| Module | Parent-provided topic reference | Original authored coverage |
| --- | --- | --- |
| 10 | LearnCpp classes/constructors/const members/composition/copying/friend functions; W3Schools C++ classes and access | Object interfaces, invariants, copying, narrowly trusted friend, basket practical |
| 11 | LearnCpp object lifetime/destructors/RAII/unique_ptr/move; W3Schools C++ memory management | Scoped values, destructor trace, one matched raw allocation, exclusive ownership, rule of zero |
| 12 | LearnCpp standard-library iterators/algorithms/lambdas/containers; W3Schools C++ STL containers | Half-open ranges, sort/find/count/count_if/accumulate, value capture, map/set/stack/queue/deque/list, packing practical |

No additional external research was claimed by this subagent. Compiler/runtime evidence is native, not inferred from a reference site's examples.

## Limits and parent follow-up

- OUTPUT-only checks establish visible results, not use of the requested technique; literal output could pass. The tasks request techniques honestly without claiming the grader proves them.
- Native checks and backend parsing do not establish browser WASM acceptance, frontend loader parity, UI task rendering, diagram correctness, or published routes. The parent owns those final checks.
- No blocking native or backend-loader issue was found.

## Reproduction and report files

Run from `/Users/piyush.patel/IdeaProjects`:

```sh
PYTHONDONTWRITEBYTECODE=1 intercourses/backend/.venv/bin/python cpp-courses/cpp-programming/.authoring/batch-10-12/audit.py
```

The audit creates only temporary compile artifacts under the profile scratch directory and refreshes this batch's `native-checks.json` and `files.txt`.

Private files:

- `README.md`: this report.
- `files.txt`: exact authored content-file list.
- `native-checks.json`: real native outputs, grade vectors, loader evidence and hashes.
- `audit.py`: replayable scoped audit.
- `authoring-data.json`: task-to-replacement mappings used to build intermediate submissions; the actual on-disk starter is authoritative.
- `author.py`: original generator, retained as provenance. It refuses to overwrite existing content and is not the rerun command for verification.
