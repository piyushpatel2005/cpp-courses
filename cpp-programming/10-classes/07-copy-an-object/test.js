test("Task 1: Implement `rename()` by assigning its `text` parameter to this object's `title`", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Original: Recipes"), true, "Expected complete line: Original: Recipes");
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Copy: Weekend meals"), true, "Expected complete line: Copy: Weekend meals");
});
