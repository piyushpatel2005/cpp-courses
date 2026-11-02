test("Task 1: Set", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Configured shelves: 4"), true);
});

test("Task 2: Return the unused places from", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Free places: 13"), true);
});
