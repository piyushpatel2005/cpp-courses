test("Task 1: Set the shared `capacity` constant to `8`", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Capacity: 8"), true, "Expected complete line: Capacity: 8");
});

test("Task 2: Make `fits()` return whether `items` is between zero and `capacity`, including both endpoints", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Fits: 1 0 0"), true, "Expected complete line: Fits: 1 0 0");
});
