test("Task 1: Use `std::sort` over the complete `prices` range", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Prices: 120 120 300 450"), true, "Expected complete line: Prices: 120 120 300 450");
});
