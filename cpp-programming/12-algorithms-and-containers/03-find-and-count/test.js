test("Task 1: Implement `contains()` with `std::find` and an endpoint comparison", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Found: 1 0"), true, "Expected complete line: Found: 1 0");
});

test("Task 2: Implement `copies()` with `std::count`", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Copies: 3"), true, "Expected complete line: Copies: 3");
});
