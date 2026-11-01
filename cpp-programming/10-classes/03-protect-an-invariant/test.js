test("Task 1: Add an early rejection guard in `spend`: return `false` if `amount` is negative or exceeds `cents`", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Too much: 0 500"), true, "Expected complete line: Too much: 0 500");
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Negative: 0 500"), true, "Expected complete line: Negative: 0 500");
});

test("Task 2: Subtract an accepted `amount` from `cents` after the guard", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Paid: 1 375"), true, "Expected complete line: Paid: 1 375");
});
