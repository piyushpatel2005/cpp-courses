# Modules 01–04 review

Reviewed all 32 lessons in published order, all 29 coding starters with references/tests, all four module quizzes, and the module-05 opening lesson with its starter/reference/test read-only. Modified only 32 lesson.md files and 29 learner main.cpp files.

## Outcomes

- Added 47 exact-position `// TODO (Task N): ...` comments: one for every numbered coding task, with no duplicate task markers. Existing task comments were replaced rather than layered with stale instructions.
- Revised specific teaching passages in every lesson. Changes distinguish source line breaks from output newlines, declarations from assignments, initialization from later execution, calculation from formatting, and chair totals from row counts. Module transitions now acknowledge supplied decision probes before teaching their loop syntax.
- Preserved front matter, code fences, numbered task text/order, references, tests, manifests and quizzes. No executable starter tokens changed.

## Verification

`verify_native.py` compiled and ran all 29 starters and 29 references with Apple Clang 21 in C++14 mode. Supplied output tests ran in isolated Node VM contexts with an assert.equal adapter: all 47 starter checks failed and all 47 reference checks passed, with exact test names verified. This is native source/output verification, not platform runtime acceptance.

Clang raw-token dumps prove all 29 starter token streams equivalent to the parent baseline after removing comments and whitespace tokens. Dump parsing rejects unconsumed output. Every task has exactly one matching marker. Actual baseline-to-final no-index whitespace checks were clean for all 61 edited files, including this currently untracked course. Final saved hashes and TODO line numbers were checked against disk.

## Before/after example

Before: “The fixture values are supplied. Replace each zero result with an expression using those names.”

After: “For cups, count the cups in all packs, then add the spares once. For chairs, find the combined chair count for one table before multiplying by the number of tables. That difference tells you where grouping matters.”

## Boundaries and remaining work

`boundary-findings.json` records all four handoffs. No broader executable correction was needed. Some fixed-output tests cannot establish use of a specific operator/loop; they were deliberately preserved. Parent owns actual loader/browser acceptance.

The parent baseline comparison detected concurrent drift in `01-first-steps/04-read-a-program/read-a-program-example.svg` and its `.excalidraw` companion. This agent did not modify either. Reconcile that artwork separately; no visual acceptance is claimed here.

## Evidence

- `review-inventory.json`: per-lesson hashes, read companions, findings, before/after prose, task list, exact TODO task/line/reason mapping, token-equivalence evidence.
- `todo-mapping.json`, `prose-changes.json`, `boundary-findings.json`.
- `verify_native.py` and `native-verification.json`: rerunnable verification and exact native outputs/test rows.
- `scoped-changes.patch`: complete diff of this agent's 61 permitted files.
- Four module text bundles preserve the full initial readings.
