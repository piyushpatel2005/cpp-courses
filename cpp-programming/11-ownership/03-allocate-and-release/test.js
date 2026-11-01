test("Task 1: Initialize the dynamically allocated integer to `24`", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Seats: 24"), true, "Expected complete line: Seats: 24");
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Cleared: 1"), true, "Expected complete line: Cleared: 1");
});
