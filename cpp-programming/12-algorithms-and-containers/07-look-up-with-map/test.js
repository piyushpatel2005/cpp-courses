test("Task 1: After the supplied missing-key guard, return `position->second`", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Cups: 12"), true, "Expected complete line: Cups: 12");
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Napkins: 0"), true, "Expected complete line: Napkins: 0");
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Keys: 2"), true, "Expected complete line: Keys: 2");
});
