test("Task 1: Use `push_front` to add `\"Inspect\"` before the existing jobs", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("First: Inspect"), true, "Expected complete line: First: Inspect");
});

test("Task 2: Use `push_back` to add `\"Label\"` after the existing jobs", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Last: Label"), true, "Expected complete line: Last: Label");
});
