test("Task 1: Call", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Applied: 7"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("No callback: 4"), true);
});

test("Task 2: Set", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Selected: 12"), true);
});
