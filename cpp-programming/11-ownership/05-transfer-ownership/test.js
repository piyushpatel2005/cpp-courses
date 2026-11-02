test("Task 1: Move `prepared` into `active` with `std::move`", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Source empty: 1"), true, "Expected complete line: Source empty: 1");
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Active: 45"), true, "Expected complete line: Active: 45");
});
