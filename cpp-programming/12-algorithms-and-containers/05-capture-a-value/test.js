test("Task 1: Define `affordable` with `[limit]` capture by value and return whether `price <= limit`", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Affordable: 2"), true, "Expected complete line: Affordable: 2");
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Current limit: 25"), true, "Expected complete line: Current limit: 25");
});
