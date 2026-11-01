test("Task 1: Implement `addStop()` using the vector's `push_back`", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Original stops: 1"), true, "Expected complete line: Original stops: 1");
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Revised stops: 2"), true, "Expected complete line: Revised stops: 2");
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Label: Saturday"), true, "Expected complete line: Label: Saturday");
});
