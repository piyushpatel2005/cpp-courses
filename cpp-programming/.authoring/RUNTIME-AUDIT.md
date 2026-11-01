# Real Chromium C++ runtime audit

## Run after authors finish

From any directory (absolute defaults are embedded):

```sh
node /Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming/.authoring/audit-runtime.mjs
```

Generated artifacts go to a NEW timestamped directory under:

`/Users/piyush.patel/.hermes/profiles/curriculum-dev/cache/scratch/cpp-course-build/runtime`

Do not run concurrently with course edits: the audit fails if source hashes change or new course files appear. No application or lesson files are written. Uses existing frontend esbuild, TypeScript and Playwright dependencies, with installed Chrome fallback when bundled Chromium is absent. Actual compiler assets are served from `intercourses/frontend/public/wasm/cpp`, only on an ephemeral loopback port; no CDN or native compiler substitution.

Useful invocations:

```sh
# Tiny generated scratch fixture, actual browser execution, both loaders:
node /Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming/.authoring/audit-runtime.mjs --smoke

# Discover final course and compare frozen plan / both loaders without executing:
node /Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming/.authoring/audit-runtime.mjs --inventory-only

# Rebuild CURRENT jobs and rerun only previously failed IDs; replace the path:
node /Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming/.authoring/audit-runtime.mjs --failed-from /absolute/prior-run/results.jsonl

# Select a module or individual job by regex:
node /Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming/.authoring/audit-runtime.mjs --select '^(strings/|probe/)'
```

Options: `--app`, `--scratch`, `--content` (parent of course directory), `--course`, `--out` (must not exist), `--plan`, `--python`, `--channel chrome`, `--timeout 30000` (per production Worker execution), `--expectations /absolute/expected.json`. Never point `--out` inside the course/app. A selected rerun is not a full-course result; `partialSelection` and `completeCourseRuntimeAudit` distinguish this.

## What is actually tested

- Bundles the ORIGINAL `cppRunner` and `worker-host.ts`; fresh real Blob Worker per job. Production compiler/link flags remain unchanged. Builds the full `runPyodideClientTests` callback extracted by TypeScript AST from current `LearnWorkspace.tsx`; no assertion shim. Its production `codeRunner.run` is bound to original cppRunner. No Monaco exists in the scratch page, so its documented submitted-code fallback applies.
- Frontend `content-loader.ts` with `CONTENT_DIR` builds the lesson and quiz inventory, including exact starter/reference/test payloads. Checks frozen plan order/type and four questions per planned module; independently checks disk lesson count.
- Real Python backend loader exports the same course; compares execution-bearing lesson fields and full quiz objects. Only outer body Markdown whitespace and omitted `readonly:false`/`hidden:false` defaults are normalized. Raw payloads remain saved.
- Coding starters must exit zero, have no stderr/compiler diagnostics, and return the exact authored test names with ALL false. Solutions require those same names with ALL true. Parse-error or missing-row substitutes cannot satisfy a starter baseline. Expectations are not learned from observed output.
- `cpp run` fences require stored `tests.yaml` output; comparison trims only outer whitespace. Complete ordinary C++ programs in lesson/quiz fences are also run. Fragments without `int main` and a conservative list of potentially unsupported/unsafe constructs are listed explicitly as skipped. This heuristic is NOT a proof of C++ memory safety; the authoring contract forbids intentional invalid/undefined-behavior examples. Review `skipped` before claiming complete snippet coverage.
- Ordinary complete examples and quiz code are **runtime-only observations** unless an explicit output expectation is supplied. Quiz answer metadata is retained, but this harness does not infer that natural-language answer text equals stdout. `runtimeOnly` lists these gaps; `completeCourseOutputAudit` is false while any executed non-probe job lacks an output/test expectation. Do not call runtime-only observations semantic passes.
- `probe/compiler-default` prints actual `__clang_version__` and `__cplusplus` through the original runner. Current smoke observed Clang **8.0.1**, **201402** (C++14); compiler stdout also contains two leading blank lines. Raw output is retained rather than prettified.

Explicit expected outputs can be provided without copying actual output as a new baseline:

```json
{
  "strings/store-and-join-text/example-0": {
    "expected_output": "Independently checked expected text"
  }
}
```

IDs come from `inventory.json`. For adversarial harness self-tests, override objects also permit `code`/`test_code`; use that only in a separate scratch diagnostic run, not final course acceptance. Overrides and their input file are hashed. `skip_reason` records a deliberate exclusion, never a passing job.

## Evidence files

`inventory.json`: full jobs/source/test text, expected names/vectors/output, hashes, skipped candidates and structural issues.

`results.jsonl`: appended immediately after each real job, raw execution/stdout/stderr, exact test rows, reasons, job hashes and elapsed time. It is re-read to verify result count and unique IDs. Existing output directories are refused.

`summary.json`: selected/recorded/failed totals, parity, source drift, runtime-only gaps, full-vs-partial flags, compiler probe and explicit scope. Exit 1 for any execution/check/loader/plan/drift failure; exit 0 means selected runtime and supplied assertions passed, not that runtime-only examples had semantic output checks.

`source-hashes.json`, `frontend.json`, `backend.json`, `parity.json`, `plan-check.json`, `selected.json`, `browser.json`, `browser.js`, `loader.cjs`, `extracted-callback.ts`, `backend-export.py` preserve reproducibility. Heavy generated artifacts stay in scratch.

This is browser compiler/OUTPUT grading and loader acceptance, **not** full app editor Run/Submit controls, navigation, rendered diagrams/prose, quiz UI or proof of the requested programming technique. Output-only tests can accept hardcoded equivalent output.

## Harness self-tests already exercised

Scratch fixture: starter false, solution true, complete example exact output, interactive exact output, quiz complete-program exact output, compiler probe. All six passed with frontend/backend parity.

Negative canaries independently rejected: accidentally passing starter, unexpected test name, compiler `#warning` in stdout, wrong inline expectation, and program exit status 7. Failure-filter rerun rebuilt clean fixture jobs and passed all five selected jobs. Full final course execution is intentionally left for the parent after authors complete their lessons.
