test("Task 1: Insert each `place` into `destinations` inside the supplied loop", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Distinct: 3"), true, "Expected complete line: Distinct: 3");
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Destinations: Hall Library Park"), true, "Expected complete line: Destinations: Hall Library Park");
});
