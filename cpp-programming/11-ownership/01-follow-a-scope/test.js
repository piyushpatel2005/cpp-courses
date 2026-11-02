test("Task 1: Inside the inner block, add `subtotal` to `collected`", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Collected cents: 325"), true, "Expected complete line: Collected cents: 325");
});
