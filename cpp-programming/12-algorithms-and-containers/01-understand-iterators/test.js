test("Task 1: Inside `sum`'s iterator loop, add the value at `position` to `total`", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Total: 13"), true, "Expected complete line: Total: 13");
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Empty: 0"), true, "Expected complete line: Empty: 0");
});
