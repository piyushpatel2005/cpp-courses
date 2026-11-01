test("Task 1: Implement the declared friend `headcount()` by returning `attendance", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Headcount: 19"), true, "Expected complete line: Headcount: 19");
});
