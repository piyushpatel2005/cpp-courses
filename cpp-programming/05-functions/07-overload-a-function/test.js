test("Task 1: Complete the int overload to return twice its parameter", () => {
  assert.equal(OUTPUT.split(/\r?\n/).filter(line => line === "Whole: 14").length, 1);
});

test("Task 2: Complete the double overload to return twice its parameter", () => {
  assert.equal(OUTPUT.split(/\r?\n/).filter(line => line === "Decimal: 4.5").length, 1);
});
