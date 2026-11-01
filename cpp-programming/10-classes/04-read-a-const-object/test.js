test("Task 1: Return the stored `value` from the const member `cents()`", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Price cents: 275"), true, "Expected complete line: Price cents: 275");
});
