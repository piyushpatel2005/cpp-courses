test("Task 1: Make `count()` return the stored `visitors` value", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Evening: 0"), true, "Expected complete line: Evening: 0");
});

test("Task 2: Make `arrive()` increase `visitors` by one", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Morning: 2"), true, "Expected complete line: Morning: 2");
});
