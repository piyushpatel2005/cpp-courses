test("Task 1: Replace false with a stream extraction chain that reads item and then quantity from record", () => {
  assert.equal(OUTPUT.trim(), "Order: Notebooks 8");
});
