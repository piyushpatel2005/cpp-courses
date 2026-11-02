test("Task 1: Append the accepted `cents` to `prices` in `add()`, after the supplied guard", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Items: 2"), true, "Expected complete line: Items: 2");
});

test("Task 2: Implement `total()` with a local running total and a range loop over `prices`", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Total cents: 375"), true, "Expected complete line: Total cents: 375");
});
