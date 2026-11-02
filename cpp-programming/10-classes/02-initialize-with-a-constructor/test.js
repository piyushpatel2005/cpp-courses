test("Task 1: Initialize `cents` from the constructor parameter `price`, rather than zero", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Adult cents: 700"), true, "Expected complete line: Adult cents: 700");
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Child cents: 375"), true, "Expected complete line: Child cents: 375");
});
