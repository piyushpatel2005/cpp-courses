test("Task 1: Initialize the `weight` member from the `kg` constructor argument", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Kilograms: 3"), true, "Expected complete line: Kilograms: 3");
});

test("Task 2: Return `weight", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Cost cents: 240"), true, "Expected complete line: Cost cents: 240");
});
