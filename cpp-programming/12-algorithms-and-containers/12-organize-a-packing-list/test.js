test("Task 1: Sort the copied vector in `ordered()` with `std::sort`", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Weights: 2 2 5 7"), true, "Expected complete line: Weights: 2 2 5 7");
});

test("Task 2: Implement `heavyCount()` using `std::count_if` and a lambda that accepts weights of at least `5` kg", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Heavy parcels: 2"), true, "Expected complete line: Heavy parcels: 2");
});

test("Task 3: Insert each `name` into `result` inside `destinations()`", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Destinations: East West"), true, "Expected complete line: Destinations: East West");
});
