test("Task 1: Use a loop over rows 1 through 4 to add row + 2 to capacity", () => {
  assert.equal(OUTPUT.split(/\r?\n/).filter(line => line === "Capacity: 18").length, 1);
});

test("Task 2: Use a separate loop over rows 1 through 4 and an if condition to count rows at most 2 in reservedRows", () => {
  assert.equal(OUTPUT.split(/\r?\n/).filter(line => line === "Reserved rows: 2").length, 1);
});
