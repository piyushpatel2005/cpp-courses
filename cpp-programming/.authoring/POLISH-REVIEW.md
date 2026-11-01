# C++ course prose, TODO, and diagram review

## Completed scope

Read and revised all 121 lessons in sequence using the course-reviewer and humanizer guidance. Review included starters, references, tests, quizzes, adjacent module boundaries, and the cumulative library project. Changes favor concrete traces, clearer reasons for an operation, and explicit task dependencies rather than decorative stories or repetitive transition sentences.

Added exactly 190 `// TODO (Task N): ...` comments across all 116 coding starters, with one marker next to every numbered task's edit location. Comments distinguish replacing a temporary value/return from inserting new statements. Completed reference solutions do not receive unfinished-work markers. The course introduction explains this convention.

Reviewed all 16 SVG diagrams and editable companions. Ten pairs needed corrections: left-aligned monospace code, preserved whitespace, four-space block indentation, expanded function/lambda bodies, separated declarations, and improved lifetime-panel spacing/connector placement. Six pairs were retained. All 16 canonical renders and native exports were visually reviewed; actual Excalidraw import/edit/export/reload succeeded. Native text editing was exercised through the mounted editor API, not keyboard typing.

## Examples of the prose changes

The reference lesson previously said only that the starter declared a copy. It now asks the learner to run it first, observe that `restock` changes while `units` does not, then change the declaration while retaining the same increment and output. The difference between a copy and a reference becomes observable.

The final report lesson no longer claims that all its new helper probes are independent. It explicitly asks learners to finish `loanText` before `bookLine`, explains why the row formatter calls it, and identifies `summaryLine` as separate work using previously completed helpers. Similar existing dependencies are now explained in the other affected lessons; grading behavior was not changed.

An example starter marker is:

```cpp
int standardCapacity() {
    // TODO (Task 1): Replace the temporary return value with the standard capacity.
    return 0;
}
```

## Verification

- Final source audit: 121 of 121 lesson bodies revised; 116 coding starters; 190 tasks and 190 correctly numbered TODO markers. No missing task marker.
- Starter executable tokens are unchanged. Each author used Clang lexical comparisons; the parent also performed a separate token comparison with negative controls. Metadata, ordered task meanings, code fences, tests, reference solutions, quizzes, and manifests were preserved.
- Actual checked-out browser C++ runner and production OUTPUT callback: 379 of 379 jobs accepted. All 116 starters fail their intended checks; all 116 solutions pass 190 checks. Complete examples without independent output expectations remain runtime-only observations, not semantic-output assertions.
- All 66 saved first-task partial submissions replay successfully against current assessments. The replay utility now uses verified fixtures instead of fragile replacements of old comment text; it refuses changed assessments or reference programs.
- A final wording correction avoided calling initialization an assignment in Return a Result. Its three runtime jobs were rerun after that correction. The complete runtime report and targeted replacement records are retained separately rather than rewriting historical results.
- The production MarkdownRenderer rendered every final lesson at 1000px and 390px viewport widths: 242 unique views, no page overflow or failed images, with two real inline C++ runs. Body hashes match final loader text. This is preview CSS, not full application workspace/navigation/quiz UI certification.
- All 16 diagrams passed browser geometry checks; canonical contact sheets were independently inspected by the parent. The actual image copier delivered 16 SVGs from 121 scanned lessons into scratch; every copied SVG matches its canonical bytes.
- Final loader structure/parity and whole new-tree Git whitespace checks passed.

The first rendering pass completed its assertions but left a server connection open and timed out during shutdown. The scratch harness now closes connections explicitly; the final full rendering pass exited successfully.

## Evidence and preservation

`polish-verification/` contains per-lesson source/TODO mappings, author review inventories, diagram review, renderer records, complete and partial runtime results, targeted wording rerun, and final learner-source hashes. Heavy screenshots/editor artifacts remain at the scratch paths recorded in those reports. Older `final-verification/` and author batch reports describe earlier source revisions; their hashes are historical.

Only this C++ course and its private authoring evidence were changed. InterCourses application code and other courses were not edited. No commit or publication was performed.

Existing short/truncated test labels were noted during review but retained, as this pass preserves assessments. Some later tasks intentionally use an earlier completed helper; the prose now states those dependencies rather than implying every later check can pass in isolation.
