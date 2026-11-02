test("Task 1: Return `std::accumulate` over `prices`, starting with `fee`", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Payable cents: 500"), true, "Expected complete line: Payable cents: 500");
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Empty cents: 50"), true, "Expected complete line: Empty cents: 50");
});
